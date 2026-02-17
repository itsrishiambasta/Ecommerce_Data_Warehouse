This project demonstrates how to build a Data Warehouse for e-commerce sales data using Python-based ETL (Extract, Transform, Load) techniques. The goal is to take raw transactional sales data, clean and transform it, and store it in a star schema inside a relational database for analytics and reporting.
The project simulates a real-world data engineering workflow, where raw CSV data is processed and loaded into structured dimension and fact tables using Python and SQL.

Technologies Used:
Python – Core programming language for ETL logic
Pandas – Data cleaning, transformation, and manipulation
SQLAlchemy – Database connection and execution
PostgreSQL – Data warehouse storage
CSV Dataset – Sample Superstore sales dataset

Data Warehouse Design
This project uses a Star Schema, which is commonly used in data warehouses.
⭐ Dimension Tables
dim_customer – Customer details (name, segment, location)
dim_product – Product information (category, sub-category)
dim_shipping – Shipping mode details
dim_date – Date attributes (day, month, quarter, year)

⭐ Fact Table
fact_sales – Stores transactional metrics such as:
Sales
Quantity
Discount
Profit
Linked to all dimension tables via keys

🔄 ETL Workflow Explained
1️⃣ Extract
Raw sales data is loaded from a CSV file using Pandas.
Encoding issues are handled during file reading.

2️⃣ Transform
Duplicate records are removed.
Date columns are converted into proper datetime format.
Missing values are handled.
Dimension tables are created by selecting relevant columns.
Date attributes (day, month, quarter, year) are derived.
Fact table is created and mapped with date_id.

3️⃣ Load
Existing tables are truncated to avoid duplicate loads.
Dimension tables are loaded first.
Fact table is loaded after all dimension keys are available.
Data is stored inside PostgreSQL under the sales schema.

#Final Output
Clean, structured data warehouse tables
Ready for:
BI dashboards
Sales analysis
Trend analysis
SQL reporting

