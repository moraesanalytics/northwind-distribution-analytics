# ==========================================
# BUSINESS RULES - NORTHWIND DISTRIBUTION
# ==========================================

import random

# -----------------------------
# Distribution of the number of items per order
# -----------------------------

ORDER_SIZE_DISTRIBUTION = {
    "single": 0.65,
    "small": 0.25,
    "large": 0.10
}

SMALL_ORDER_WEIGHTS = {
    2: 50,
    3: 25,
    4: 15,
    5: 10
}

LARGE_ORDER_WEIGHTS = {
    6: 35,
    7: 20,
    8: 15,
    9: 10,
    10: 8,
    11: 7,
    12: 5
}

# -----------------------------
# Chance of a discount
# -----------------------------

DISCOUNT_CHANCE = 0.2

MIN_DISCOUNT_PERCENT = 0
MAX_DISCOUNT_PERCENT = 40

# -----------------------------
# Warehouses
# -----------------------------

WAREHOUSES = [1, 2, 3]

# -----------------------------
# Quantity sold
# -----------------------------

MIN_QUANTITY = 1
MAX_QUANTITY = 4


def choose_order_size():
    """
    Defines how many items an order will have.
    """

    order_type = random.choices(
        population=["single", "small", "large"],
        weights=[65, 25, 10],
        k=1
    )[0]

    if order_type == "single":
        return 1

    if order_type == "small":
        return random.choices(
            population=list(SMALL_ORDER_WEIGHTS.keys()),
            weights=list(SMALL_ORDER_WEIGHTS.values()),
            k=1
        )[0]

    return random.choices(
        population=list(LARGE_ORDER_WEIGHTS.keys()),
        weights=list(LARGE_ORDER_WEIGHTS.values()),
        k=1
    )[0]