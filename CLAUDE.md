# NorthWind Distribution Analytics

Context for anyone — human or AI — joining this project.

---

## What this is

A Business Intelligence **portfolio project**, deliberately over-engineered.

It simulates a complete BI solution for a fictional distribution company. It is **not** the Microsoft Northwind sample database — everything was rebuilt from scratch so that every business rule is a deliberate choice rather than an inherited one.

The audience is recruiters, BI managers and potential consulting clients. So every decision should look like something a **BI consultant would deliver to a real company**, not like a tutorial or a coding exercise.

Priorities, in order: **architecture · scalability · readability · storytelling · business value**. Never shortcuts.

> If two solutions exist, pick the one that would impress a senior BI manager reviewing this repository.
> Do not simplify the project just because an easier path exists. It is intentionally ambitious.

---

## About the developer

**João Victor Moraes** — Data & Business Intelligence Analyst (Brazil). Working toward an international BI/Analytics career and a consulting practice, **Moraes Analytics**.

He prefers **understanding the implementation** over receiving code. So:

- **Explain architectural decisions.** Why this approach, not just what it does.
- **Keep functions modular.** One responsibility each.
- **Comment only where it adds value** — a constraint the code can't express. Not a narration of the next line.
- **Avoid unnecessary abstractions.** No cleverness for its own sake.
- **Prefer explicit code over clever code.**
- **Think about maintainability.** This will be read by senior engineers.
- **Never invent measures that don't exist.** If a new measure is needed, propose it first and wait.

---

## The pipeline

```
Excel → Python generator → business rules → CSV
      → Power Query → star schema → DAX
      → Executive Dashboard (Native) + Executive Dashboard (HTML)
      → Documentation → GitHub → LinkedIn
```

---

## BI philosophy

**Storytelling first.** Every chart exists because it answers a business question. Nothing is decorative. If a visual can't be tied to a question, it doesn't ship.

The Executive Overview answers:

- How much are we selling?
- Are we profitable?
- How are we evolving?
- Where is revenue coming from?
- Who are our best customers?
- Which products matter most?
- How is daily performance behaving?
- How does the current month compare to the previous one?
- Which categories deserve attention?

**Chart conventions:** avoid pie charts; prefer horizontal bars.

---

## The two dashboards

Both tell **exactly the same story**. Only the rendering engine changes.

| | Purpose |
|---|---|
| **Executive Overview (Native)** | Demonstrate traditional Power BI expertise. 16 visuals. |
| **Executive Overview (HTML)** | Demonstrate engineering capability *beyond* Power BI. 1 visual. |

### The HTML page is the flagship

The entire page is rendered by **one DAX measure** that outputs HTML + CSS + JavaScript + SVG + JSON as a single string. The HTML Content visual renders it and executes the JS.

Power BI supplies only **filtered row-level data**. JavaScript is the aggregation engine. This intentionally recreates Power BI's own interactions — cross-filtering, highlight/dim, Ctrl and Shift selection — inside the browser.

---

## Design philosophy

It should look like a **modern SaaS product**, not like default Power BI.

Inspirations: **Stripe · Linear · Vercel · Notion**.

- Large white space
- Rounded cards, subtle shadows
- Minimal color palette (indigo `#6366F1` / `#4F46E5`)
- Professional typography
- Clean, business-first layout

The concepts came from executive dashboards used in real companies — but layouts are never copied, only ideas: KPI cards, daily performance, revenue evolution, period comparison, composition analysis, executive tables, heatmaps, insights.

**It should feel like software, not like slides.**

---

## Hard-won technical rules

These cost real debugging time. Do not rediscover them.

### DAX

- **`rows` is a reserved word.** So is `by`. Name them `rows1`, `barY`.
- **`SaleID` is TEXT** (`SO-2024-000001`), not a number. Coercing it to a number collapses every row into one key — `DISTINCTCOUNT` silently returns `1` and Average Ticket becomes the entire revenue. Nothing errors; the dashboard just lies.
- **There is no backslash escape in DAX.** `\"` is a syntax error.
- Use `FORMAT(x, fmt, "en-US")` for JSON payloads (decimal `.`) and `"pt-BR"` for display.
- Append `+ 0` inside `FORMAT` to turn `BLANK()` into `0` — otherwise it emits `""` and breaks the JSON.

### The HTML measure

- The measure body is **one DAX string literal**. A single unescaped `"` — **even inside a JavaScript comment** — terminates it, and Power BI then tries to parse your HTML as a DAX expression. Every `"` in CSS/JS must be doubled (`""`). Use `'` in comments.
- **`height: 100%` collapses to zero** — the visual's iframe auto-sizes to its content. Use `100vh`, or explicit pixel rows in a CSS grid.
- **Dynamically injected `<script>` tags are blocked** by the sandbox, silently. The CDN tag must be in `<head>`.
- **The CDN loads async.** On tab switch the iframe is rebuilt and the inline script can run before ApexCharts exists. Guard with a retry loop.
- **ApexCharts' hit-testing lies** in a bar + line combo — wrong `dataPointIndex`. Tooltips and clicks are hand-written against `getBoundingClientRect()`.
- **Animations must be gated.** `renderAll()` runs on every cross-filter click; unguarded entrance animations make the whole page flicker.
- The measure can be tested **outside Power BI**: extract the JS, syntax-check it, run the page in jsdom with a synthetic payload and a stubbed `ApexCharts`, and drive real clicks at it.

### Working agreement

- **Do not edit the `.pbip` files while Power BI Desktop has the project open.** Desktop holds state in memory and will overwrite external changes on save. Wait for explicit authorization.
- Deliver new/changed measures as standalone `.dax` files in `powerbi/HTML Measures/`.

---

## Repository

```
powerbi/
  pbip/            source of truth (TMDL + JSON, readable, diffable)
  pbix/            packaged file, for one-click download
  HTML Measures/   standalone .dax measures
data/ generators/ utils/ main.py    the Python data pipeline
docs/development.md                 technical write-up
```

Every folder should have a purpose. Every file should justify its existence. This repository is part of the portfolio — it should read like an enterprise project.

---

## Roadmap

Sales Analysis · Customer Analysis · Inventory · Forecasting · Operational Analysis · drill-through pages · additional HTML pages.

**The architecture must support expansion.** Solutions should be reusable in future Moraes Analytics consulting engagements.
