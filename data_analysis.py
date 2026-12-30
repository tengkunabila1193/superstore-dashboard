
# Step 4: Exploratory Data Analysis (EDA)

import pandas as pd
import sqlite3

# 1. Retrieve data from SQLite3

conn = sqlite3.connect("superstore.db")

df = pd.read_sql_query("SELECT * FROM sales", conn)

conn.close()

print("Dataset Dimensions:")
print(df.shape)

print("\nFirst Five Records:")
print(df.head())

# 2. Convert date columns

df["order_date"] = pd.to_datetime(df["order_date"])

df["ship_date"] = pd.to_datetime(df["ship_date"])

print("\nDate Column Data Types:")
print(df[["order_date", "ship_date"]].dtypes)


## Page 1: Sales Overview
# 3. Overall sales performance

total_sales = df["sales"].sum()

total_orders = df["order_id"].nunique()

average_order_value = total_sales / total_orders

print("\nOverall Sales Performance:")
print("Total Sales:", round(total_sales, 2))
print("Total Orders:", total_orders)
print("Average Order Value:", round(average_order_value, 2))

# 4. Yearly sales performance

yearly_sales = df.groupby("year")["sales"].sum()

print("\nYearly Sales Performance:")
print(yearly_sales)

# 5. Year-over-year sales growth

yearly_orders = df.groupby("year")["order_id"].nunique()

yearly_growth = yearly_sales.pct_change() * 100

print("\nYear-over-Year Sales Growth (%):")
print(yearly_growth.round(2))

# 6. Monthly sales trends

monthly_sales = df.groupby("year_month")["sales"].sum()

print("\nMonthly Sales Trends:")
print(monthly_sales)

# 7. Sales by region

regional_sales = (
    df.groupby("region")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Region:")
print(regional_sales)

## Page 2: Product & Customer Analysis
# 8. Sales by product category

category_sales = (
    df.groupby("category")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Product Category:")
print(category_sales)

# 9. Sales by sub-category

subcategory_sales = (
    df.groupby("sub_category")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Sub-Category:")
print(subcategory_sales)

# 10. Top 10 products by sales

top_products = (
    df.groupby("product_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Sales:")
print(top_products)

# Product performance table
product_performance = (
    df.groupby("product_name")
    .agg(
        Total_Orders=("order_id", "nunique"),
        Total_Sales=("sales", "sum")
    )
    .reset_index()
)

# Calculate revenue share
product_performance["Revenue_Share"] = (
    product_performance["Total_Sales"]
    / df["sales"].sum()
) * 100

# Sort by highest sales
product_performance = product_performance.sort_values(
    "Total_Sales",
    ascending=False
)

print("\nTop 10 Product Performance:")
print(product_performance.head(10).round(2))

# 11. Sales by customer segment

segment_sales = (
    df.groupby("segment")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Customer Segment:")
print(segment_sales)

# 12. Top 10 states by sales

top_states = (
    df.groupby("state")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 States by Sales:")
print(top_states)

# 13. Prepare monthly sales for forecasting

forecast_data = (
    df.groupby("year_month")["sales"]
    .sum()
    .reset_index()
)

forecast_data["year_month"] = pd.to_datetime(
    forecast_data["year_month"],
    format="%Y-%m"
)

forecast_data = forecast_data.sort_values("year_month")

print("\nMonthly Sales Data for Forecasting:")
print(forecast_data.head())

print("\nTotal Monthly Observations:")
print(len(forecast_data))