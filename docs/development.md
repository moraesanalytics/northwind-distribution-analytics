# Development notes

Everything that didn't belong in the [README](../README.md) — the semantic model in detail, and the constraints of building a dashboard inside a DAX string.

---

## Semantic model

Star schema. `SalesItems` is the fact table; everything else is a dimension.

```
Calendar ──┐
           ├── SalesHeader ── SalesItems ── Products ── Suppliers
Customers ─┤        │              │
SalesRep ──┘        │              └── Warehouses
                    └── (channel, payment method, order status)
```

### Calculated columns on `SalesItems`

```dax
Gross Sales    = UnitPrice * Quantity
Total Discount = Gross Sales * Discount / 100
Net Sales      = Gross Sales - Total Discount
Cost           = Quantity * RELATED(Products[UnitCost])
Net Profit     = Net Sales - Cost
```

### `SaleID` is text, not a number

`SalesItems[SaleID]` looks like an ID but it's a **string** — `SO-2024-000001`.

Anything that coerces it to a number turns every row into `NaN`, which is a single key. `DISTINCTCOUNT` then returns **1** — and since Average Ticket is `sales / orders`, it silently becomes the entire revenue. Nothing errors. The dashboard just quietly lies.

This bit me twice: once in `FORMAT(SalesItems[SaleID], "0")` on the DAX side, once in `+a[7]` on the JS side.

---

## The HTML page

The `HTML Page` measure is 1,739 lines: 264 of CSS, 1,221 of JavaScript, and the DAX that assembles the payload. It runs inside the [HTML Content visual](https://github.com/dm-p/powerbi-visuals-html-content) (the full version — the *lite* one doesn't execute JavaScript).

### The payload

DAX emits the fact table as one delimited string, plus dictionaries:

```
ymd, pid, cid, rid, wid, sales, cost, qty, saleid, channel, payment
```

Rows separated by `|`, fields by `,`. The two text fields (channel, payment method) go last — safe only because no value contains a comma. Check before you add a third.

Facts are emitted with `ALL(Calendar)` — history is needed for MoM, YoY and the projection — and the Power BI date filter travels separately, as a list of "base months" the JS applies as its own scope.

### Cross-filter model

`SEL` holds one selection set per source. `filters()` turns them into predicates; `rowsFor(origin)` applies all of them **except** the origin's own, which is why a block highlights instead of filtering itself.

`rowsHist()` is the same thing over all months, minus the temporal filters (`trend`, `daily`, `cvp`) — because a day-level filter would distort the monthly totals that MoM and YoY are built from.

One trap: `refMonths()` calls `rowsFor(null)`, which calls `filters()`. So **nothing inside `filters()` may depend on `rowsFor()`** or you get infinite recursion. The Current-vs-Previous block needs to know its reference months inside a predicate — it reads `SEL.months` directly instead.

---

## Constraints of the HTML Content visual

Six things that cost time.

### 1. The measure body is one DAX string literal

A single unescaped `"` terminates it — **even inside a JavaScript comment**. Power BI then tries to parse the rest of your HTML as a DAX expression, and you get an error like:

> Cannot convert value `'</script><script>(function(){...'` of type Text to type Number.

Every `"` in the CSS/JS must be doubled (`""`). Simplest rule: use `'` everywhere, including in comments, and reserve `""` for the few places JS genuinely needs a double quote.

### 2. `height: 100%` collapses to zero

The visual's iframe **auto-sizes to its content**, so a root element asking for `100%` of nothing gets nothing. Use `100vh` — or, for a fixed-size page like this one, explicit pixel rows in a CSS grid.

### 3. Dynamically injected scripts are blocked

The CDN `<script src>` must be in `<head>` at parse time. Injecting a `<script>` tag at runtime **fails silently** — the sandbox drops it, no error, no console message.

### 4. The CDN loads asynchronously

Switch tabs and Power BI rebuilds the iframe. Your inline script can run before ApexCharts finishes downloading, and you get `ApexCharts is not defined` — but only sometimes, which is worse. Guard it:

```js
function boot(){
  if(typeof ApexCharts==='undefined'){ setTimeout(boot,50); return; }
  /* ... */
}
```

### 5. ApexCharts lies about which bar you clicked

In a **bar + line combo**, its internal `dataPointIndex` is off — tooltips point at the wrong column, click handlers select the neighbour. `tickPlacement`, `states.filter`, `followCursor` — none of it fixes the root cause.

The fix here was to disable the native tooltip entirely (`tooltip: {enabled: false}`) and hand-write hover and click against `getBoundingClientRect()`, finding the nearest bar by x-distance.

### 6. `rows` is a reserved word in DAX

`VAR rows = ...` is a syntax error. So is `by`. Name them `rows1` and `barY`.

---

## Rendering rules that matter

- **Animations are gated.** `renderAll()` runs on every cross-filter click. If entrance animations replayed each time, the whole page would flicker. Title, cards, charts and composition bars only animate on load (and on their own navigation arrows). The KPI counters are the deliberate exception — there, the animation *is* the information: they roll from the old value to the new one.
- **The chart needs a real pixel height.** `position: absolute; inset: 0` inside a `position: relative; min-height: 150px` parent. ApexCharts won't render into a zero-height box.
- **Pass `width: '100%'` or a number** to ApexCharts, never a string like `'1104px'` — it silently renders nothing.

---

## Testing without Power BI

The measure is just a string that produces an HTML document, which means you can test it outside Power BI entirely. Extract the JS, syntax-check it, then run the whole page in [jsdom](https://github.com/jsdom/jsdom) with a synthetic payload and a stubbed `ApexCharts` — and drive real clicks at it to verify cross-filtering.

That's how every block here was validated before it ever touched the report.
