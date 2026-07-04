import random
from utils.business_rules import (
    DISCOUNT_CHANCE,
    MIN_DISCOUNT_PERCENT,
    MAX_DISCOUNT_PERCENT,
    MIN_QUANTITY,
    MAX_QUANTITY,
    WAREHOUSES
)

# ===========================
# KITS
# ===========================

PURCHASE_KITS = {

    "Office Setup": [
        1,   
        19,  
        14   
    ],

    "Corporate Lenovo": [
        5,
        19,
        14
    ],

    "Gaming Setup": [
        18,  
        20,  
        19,  
        21,  
    ],

    "Streaming Setup": [
        25,  
        23,  
        26,  
        28   
    ],

    "Storage Upgrade": [
        9,
        10,
        11,
        12,
        13
    ]

}

KIT_PROBABILITY = 0.35


def random_quantity():

    return random.randint(
        MIN_QUANTITY,
        MAX_QUANTITY
    )


def random_discount():

    if random.random() > DISCOUNT_CHANCE:
        return 0

    return round(
        random.uniform(
            MIN_DISCOUNT_PERCENT,
            MAX_DISCOUNT_PERCENT
        ) / 100,
        2
    )


def random_warehouse():

    return random.choice(
        WAREHOUSES
    )


def choose_products(product_ids, number_of_items):
    """
    Select the products for the order.

    35% of orders use a kit.
    """

    if random.random() < KIT_PROBABILITY:

        kit = random.choice(
            list(PURCHASE_KITS.values())
        )

        if len(kit) >= number_of_items:
            return random.sample(
                kit,
                number_of_items
            )

        chosen = kit.copy()

        remaining = list(
            set(product_ids) - set(chosen)
        )

        while len(chosen) < number_of_items:
            product = random.choice(remaining)

            if product not in chosen:
                chosen.append(product)

        return chosen

    return random.sample(
        product_ids,
        number_of_items
    )