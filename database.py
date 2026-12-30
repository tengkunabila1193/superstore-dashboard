
# Step 3: SQLite3 Database Storage and Retrieval

import pandas as pd
import sqlite3

# 1. Import cleaned dataset
df = pd.read_csv("cleaned_superstore.csv")

print("Cleaned Dataset Dimensions:")
print(df.shape)

# 2. Create SQLite3 database
conn = sqlite3.connect("superstore.db")

print("\nSQLite3 database connected successfully.")

# 3. Create cursor
c = conn.cursor()

print("\nSQLite3 cursor created successfully.")

# 4. Create sales table
c.execute(""" CREATE TABLE IF NOT EXISTS sales (
    row_id INTEGER PRIMARY KEY,
    order_id TEXT,
    order_date TEXT,
    ship_date TEXT,
    ship_mode TEXT,
    customer_id TEXT,
    customer_name TEXT,
    segment TEXT,
    country TEXT,
    city TEXT,
    state TEXT,
    postal_code TEXT,
    region TEXT,
    product_id TEXT,
    category TEXT,
    sub_category TEXT,
    product_name TEXT,
    sales REAL,
    year INTEGER,
    month INTEGER,
    year_month TEXT,
    shipping_days INTEGER)
""")

print("\nSales table created successfully.")

# 5. Prepare data for insertion

# Define columns in the same order as the database table
columns = [
    "Row ID", "Order ID", "Order Date", "Ship Date",
    "Ship Mode", "Customer ID", "Customer Name",
    "Segment", "Country", "City", "State",
    "Postal Code", "Region", "Product ID",
    "Category", "Sub-Category", "Product Name",
    "Sales", "Year", "Month", "YearMonth",
    "ShippingDays"
]

# Arrange columns in the correct order
df = df[columns]

# Convert missing values into None
df = df.astype(object).where(pd.notna(df), None)

# Convert DataFrame records into tuples
records = list(df.itertuples(index=False, name=None))

print("\nRecords prepared for insertion:")
print(len(records))

# 6. Insert records into SQLite3

# Remove existing records before inserting cleaned data
c.execute("DELETE FROM sales")

# Insert cleaned records
c.executemany("""
    INSERT INTO sales (
        row_id, order_id, order_date, ship_date,
        ship_mode, customer_id, customer_name,
        segment, country, city, state, postal_code,
        region, product_id, category, sub_category,
        product_name, sales, year, month,
        year_month, shipping_days
    )
    VALUES (
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
    )
""", records)

# Save data/records into the database
conn.commit()

print("\nRecords inserted successfully.")

# 7. Retrieve records from SQLite3

c.execute("SELECT * FROM sales ORDER BY row_id LIMIT 5")
rows = c.fetchall()

print("\nFirst Five Records from SQLite3:")
for row in rows:
    print(row)

# 8. Verify total records

c.execute("SELECT COUNT(*) FROM sales")
total_records = c.fetchone()[0]

print("\nTotal Records in SQLite3:")
print(total_records)

# 9. Verify total sales

c.execute("SELECT SUM(sales) FROM sales")
total_sales = c.fetchone()[0]

print("\nTotal Sales in SQLite3:")
print(round(total_sales, 2))

# 10. Verify database table structure

c.execute("PRAGMA table_info(sales)")
table_info = c.fetchall()

print("\nDatabase Table Structure:")
for column in table_info:
    print(column[1], "-", column[2])

# 11. Close the database connection
conn.close()

print("\nSQLite3 database connection closed successfully.")