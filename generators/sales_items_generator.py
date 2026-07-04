from pathlib import Path

import pandas as pd

from utils.price_engine import PriceEngine


class SalesItemsGenerator:

    def __init__(self):

        # Project root
        self.base_path = Path(__file__).resolve().parent.parent

        # Excel database
        self.database_path = (
            self.base_path /
            "data" /
            "NorthWind_DataBase.xlsx"
        )

        # Output folder
        self.output_path = (
            self.base_path /
            "data" /
            "output"
        )

        self.output_path.mkdir(
            exist_ok=True
        )

        # DataFrames
        self.sales_header = None
        self.products = None
        self.product_prices = None
        self.warehouses = None

        # Engines
        self.price_engine = None

        # Output records
        self.records = []

        # Counter
        self.sale_item_id = 1

        self.load_data()

    def load_data(self):
        """
        Load every worksheet required by the generator.
        """

        print("Loading workbook...")

        self.sales_header = pd.read_excel(
            self.database_path,
            sheet_name="SalesHeader"
        )

        self.products = pd.read_excel(
            self.database_path,
            sheet_name="Products"
        )

        self.product_prices = pd.read_excel(
            self.database_path,
            sheet_name="ProductPrices"
        )

        self.warehouses = pd.read_excel(
            self.database_path,
            sheet_name="Warehouses"
        )

        self.price_engine = PriceEngine(
            self.product_prices
        )

        print("Workbook loaded successfully.")

    def get_items_count(self):
        """
        Returns how many items a sales order should contain.
        """

        import random

        roll = random.random()

        if roll < 0.65:
            return 1

        elif roll < 0.90:
            return random.randint(2, 5)

        return random.randint(6, 12)
    
    def choose_products(self, quantity):
        """
        Select products for the current sales order.
        """

        from utils.helpers import choose_products

        product_ids = self.products["ProductID"].tolist()

        return choose_products(
            product_ids,
            quantity
        )
    
    def generate_quantity(self, category):
        """
        Generate sold quantity based on product category.
        """

        import random

        if category == "Laptop":
            return random.randint(1, 2)

        elif category == "Storage":
            return random.randint(1, 6)

        elif category == "Monitor":
            return random.randint(1, 3)

        return random.randint(1, 5)
    
    def generate_discount(self, unit_price):

        from utils.helpers import random_discount

        return random_discount(unit_price)
    
    def choose_warehouse(self):

        from utils.helpers import random_warehouse

        return random_warehouse()
    
    def generate(self):
        """
        Generate the SalesItems dataset.
        """

        print("\nGenerating SalesItems...\n")

        for _, sale in self.sales_header.iterrows():

            sale_id = sale["SaleID"]
            sale_date = sale["Date"]

            # Define how many products this order will contain
            items_count = self.get_items_count()

            # Select products
            selected_products = self.choose_products(items_count)

            for product_id in selected_products:

                product = self.products[
                    self.products["ProductID"] == product_id
                ].iloc[0]

                category = product["Category"]

                quantity = self.generate_quantity(category)

                warehouse = self.choose_warehouse()

                unit_price = self.price_engine.get_price(
                    product_id,
                    sale_date
                )

                discount = self.generate_discount(unit_price)

                self.records.append({

                    "SaleItemID": self.sale_item_id,

                    "SaleID": sale_id,

                    "ProductID": product_id,

                    "WarehouseID": warehouse,

                    "Quantity": quantity,

                    "UnitPrice": unit_price,

                    "Discount": discount

                })

                self.sale_item_id += 1

        print(f"Generated {len(self.records):,} Sales Items.")

    def export(self):
        """
        Export generated SalesItems to CSV.
        """

        df = pd.DataFrame(self.records)

        output_file = (
            self.output_path /
            "SalesItems.csv"
        )

        df.to_csv(
            output_file,
            index=False
        )

        print("\n====================================")
        print(" SalesItems Generator Completed")
        print("====================================")
        print(f"Orders processed    : {len(self.sales_header)}")
        print(f"Items generated     : {len(df)}")
        print(f"Average items/order : {len(df)/len(self.sales_header):.2f}")
        print(f"\nOutput file:")
        print(output_file)
        print("====================================")