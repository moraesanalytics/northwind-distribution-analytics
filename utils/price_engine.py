import pandas as pd


class PriceEngine:

    def __init__(self, price_table: pd.DataFrame):

        self.price_table = price_table.copy()

        self.price_table["StartDate"] = pd.to_datetime(
            self.price_table["StartDate"],
            dayfirst=True
        )

        self.price_table["EndDate"] = pd.to_datetime(
            self.price_table["EndDate"],
            dayfirst=True,
            errors="coerce"
        )

    def get_price(self, product_id: int, sale_date):

        sale_date = pd.to_datetime(sale_date)

        prices = self.price_table[
            self.price_table["ProductID"] == product_id
        ]

        row = prices[
            (prices["StartDate"] <= sale_date) &
            (
                prices["EndDate"].isna() |
                (prices["EndDate"] >= sale_date)
            )
        ]

        if row.empty:
            raise Exception(
                f"No price found for Product {product_id} on {sale_date}"
            )

        return float(row.iloc[0]["UnitPrice"])