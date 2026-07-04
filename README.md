<p align="center">

<img src="assets/banner.png"/>

</p>

# NorthWind Distribution Analytics

Python | Power BI | DAX | Pandas | Business Intelligence

A modern Business Intelligence project built on top of an enhanced NorthWind dataset.

Instead of using the original Microsoft NorthWind database, this project recreates the business model with realistic sales data, historical product prices and scalable datasets for Power BI dashboards.

---

## Project Goals

- Build a realistic sales database
- Simulate historical product prices
- Generate multi-item orders
- Create a scalable BI model
- Develop interactive Power BI dashboards
- Showcase Business Intelligence best practices

---

## Project Structure

NorthWind Distribution/

│

├── data/

│ ├── NorthWind_DataBase.xlsx

│ └── output/

│

├── generators/

│ └── sales_items_generator.py

│

├── utils/

│ ├── business_rules.py

│ ├── helpers.py

│ └── price_engine.py

│

├── main.py

├── requirements.txt

└── README.md

---

## Dataset

The project contains:

- Customers
- Products
- Historical Product Prices
- Sales Header
- Sales Items
- Suppliers
- Warehouses
- Sales Representatives

---

## SalesItems Generator

The SalesItems Generator was developed to simulate realistic sales behavior.

Business rules include:

- 65% of orders contain 1 product
- 25% contain between 2 and 5 products
- 10% contain between 6 and 12 products

The generator also:

- Uses historical product prices
- Generates warehouse allocation
- Simulates discounts
- Creates realistic quantities

---

## Technologies

- Python
- Pandas
- OpenPyXL
- Power BI
- DAX
- Power Query

---

## Future Improvements

- Inventory movements
- Purchase Orders
- Shipment tracking
- Product categories hierarchy
- Customer lifetime value analysis
- Forecasting models

---

## Author

João Victor Moraes

Data Analyst | Business Intelligence

LinkedIn:
https://linkedin.com/in/joão-victor-moraes-3b4b60290

GitHub:
https://github.com/moraesanalytics