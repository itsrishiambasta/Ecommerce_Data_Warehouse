import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# ==========================================================
# 1️⃣ DATABASE CONNECTION
# ==========================================================

url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="R4Rishi",
    host="localhost",
    port=5432,
    database="ecommerce_dw"
)

engine = create_engine(url)

# ==========================================================
# 2️⃣ TRUNCATE TABLES
# ==========================================================

with engine.connect() as conn:
    conn.execute(text("TRUNCATE TABLE sales.fact_sales CASCADE;"))
    conn.execute(text("TRUNCATE TABLE sales.dim_customer CASCADE;"))
    conn.execute(text("TRUNCATE TABLE sales.dim_product CASCADE;"))
    conn.execute(text("TRUNCATE TABLE sales.dim_shipping CASCADE;"))
    conn.execute(text("TRUNCATE TABLE sales.dim_date CASCADE;"))
    conn.commit()

print("✅ Tables truncated successfully")


# ==========================================================
# 3️⃣ LOAD RAW DATA
# ==========================================================

df = pd.read_csv(
    "F:/PROJECTS/Ecommerce-Sales-Warehouse/Data/raw/archive/Sample - Superstore.csv",
    encoding="cp1252"
)

print("✅ Raw data loaded successfully")


# ==========================================================
# 4️⃣ DATA CLEANING
# ==========================================================

df = df.drop_duplicates()

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

df = df.fillna("Unknown")

print("✅ Data cleaned successfully")


# ==========================================================
# 5️⃣ CREATE DIMENSION TABLES
# ==========================================================

# ---------- DIM CUSTOMER ----------
dim_customer = df[[
    "Customer ID",
    "Customer Name",
    "Segment",
    "Country",
    "City",
    "State",
    "Region"
]].copy()

dim_customer.columns = [
    "customer_id",
    "customer_name",
    "segment",
    "country",
    "city",
    "state",
    "region"
]

dim_customer = dim_customer.drop_duplicates(subset=["customer_id"])


# ---------- DIM PRODUCT ----------
dim_product = df[[
    "Product ID",
    "Product Name",
    "Category",
    "Sub-Category"
]].copy()

dim_product.columns = [
    "product_id",
    "product_name",
    "category",
    "sub_category"
]

dim_product = dim_product.drop_duplicates(subset=["product_id"])


# ---------- DIM SHIPPING ----------
dim_shipping = df[["Ship Mode"]].copy()
dim_shipping.columns = ["ship_mode"]
dim_shipping = dim_shipping.drop_duplicates(subset=["ship_mode"])


# ---------- DIM DATE ----------
dim_date = df[["Order Date"]].drop_duplicates().copy()

dim_date["day"] = dim_date["Order Date"].dt.day
dim_date["month"] = dim_date["Order Date"].dt.month
dim_date["month_name"] = dim_date["Order Date"].dt.month_name()
dim_date["quarter"] = dim_date["Order Date"].dt.quarter
dim_date["year"] = dim_date["Order Date"].dt.year

dim_date = dim_date.rename(columns={"Order Date": "full_date"})

print("✅ Dimension tables created")


# ==========================================================
# 6️⃣ LOAD DIMENSION TABLES
# ==========================================================

dim_customer.to_sql("dim_customer", engine, schema="sales", if_exists="append", index=False)
dim_product.to_sql("dim_product", engine, schema="sales", if_exists="append", index=False)
dim_shipping.to_sql("dim_shipping", engine, schema="sales", if_exists="append", index=False)
dim_date.to_sql("dim_date", engine, schema="sales", if_exists="append", index=False)

print("✅ Dimension tables loaded successfully")


# ==========================================================
# 7️⃣ CREATE FACT DATAFRAME
# ==========================================================

fact_sales = df[[
    "Order ID",
    "Customer ID",
    "Product ID",
    "Ship Mode",
    "Order Date",
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]].copy()

fact_sales.columns = [
    "order_id",
    "customer_id",
    "product_id",
    "ship_mode",
    "order_date",
    "sales",
    "quantity",
    "discount",
    "profit"
]

print("✅ Fact dataframe created")


# ==========================================================
# 8️⃣ FETCH DIM_DATE FROM DB
# ==========================================================

dim_date_db = pd.read_sql(
    "SELECT date_id, full_date FROM sales.dim_date",
    engine
)

# Convert full_date to datetime (VERY IMPORTANT)
dim_date_db["full_date"] = pd.to_datetime(dim_date_db["full_date"])


print("✅ dim_date fetched from database")


# ==========================================================
# 9️⃣ MAP date_id
# ==========================================================

fact_sales = fact_sales.merge(
    dim_date_db,
    left_on="order_date",
    right_on="full_date",
    how="left"
)

fact_sales.drop(columns=["order_date", "full_date"], inplace=True)

print("✅ date_id mapped successfully")


# ==========================================================
# 🔟 FINAL FACT STRUCTURE
# ==========================================================

fact_sales = fact_sales[[
    "order_id",
    "customer_id",
    "product_id",
    "date_id",
    "ship_mode",
    "quantity",
    "sales",
    "discount",
    "profit"
]]

print("✅ Fact table ready")


# ==========================================================
# 1️⃣1️⃣ LOAD FACT TABLE
# ==========================================================

fact_sales.to_sql(
    "fact_sales",
    engine,
    schema="sales",
    if_exists="append",
    index=False
)

print("🎉 ETL PROCESS COMPLETED SUCCESSFULLY")
