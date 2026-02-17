# Data Warehouse Schema

## Fact Table
Fact_Sales
- order_id (PK)
- customer_id (FK)
- product_id (FK)
- date_id (FK)
- quantity
- sales
- discount
- profit

## Dimension Tables

Dim_Customer
- customer_id (PK)
- customer_name
- segment
- region
- state
- city
- country

Dim_Product
- product_id (PK)
- product_name
- category
- sub_category

Dim_Date
- date_id (PK)
- full_date
- day
- month
- quarter
- year

Dim_Shipping
- ship_mode
