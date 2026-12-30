
# Step 2: Data Cleaning

import pandas as pd

# Import the original dataset
df = pd.read_csv("Superstore Sales.csv")

# Display dataset dimensions
print("Original Dataset Dimensions:")
print(df.shape)

# 1. Check missing values

print("\nMissing Values:")
print(df.isnull().sum())

# 2. Check duplicate records

print("\nFully Duplicated Rows:")
print(df.duplicated().sum())

print("\nDuplicated Row IDs:")
print(df["Row ID"].duplicated().sum())

# 3. Check data types

print("\nData Types Before Cleaning:")
print(df.dtypes)

# 4. Convert date columns

df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y", errors="coerce")

df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%d/%m/%Y", errors="coerce")

print("\nDisplay the first five rows after conversion:")
print(df[["Row ID", "Order Date", "Ship Date"]].head())

print("\nData Types After Date Conversion:")
print(df[["Order Date", "Ship Date"]].dtypes)

print("\nInvalid Dates:")
print(df[["Order Date", "Ship Date"]].isnull().sum())

# 5. Check Sales values

print("\nSales Data Type:")
print(df["Sales"].dtype)

print("\nMissing Sales:")
print(df["Sales"].isnull().sum())

print("\nZero Sales:")
print((df["Sales"] == 0).sum())

print("\nNegative Sales:")
print((df["Sales"] < 0).sum())

print("\nTotal Sales:")
print(round(df["Sales"].sum(), 2))

# 6. Check Inconsistent Customer ID (based on the Excel file)

customers = [
    "Robert Marley",
    "Raymond Messe",
    "Roland Murray"]

check_ids = df[df["Customer Name"].isin(customers)]

print("\nCustomer IDs for Affected Customers:")
print(check_ids[
        ["Row ID", "Customer ID", "Customer Name"]
    ].to_string(index=False))

# 7. Create additional columns

# Extract year
df["Year"] = df["Order Date"].dt.year

# Extract month number
df["Month"] = df["Order Date"].dt.month

# Create year-month period
df["YearMonth"] = df["Order Date"].dt.strftime("%Y-%m")

# Calculate shipping duration
df["ShippingDays"] = (df["Ship Date"] - df["Order Date"]).dt.days

# Check invalid shipping durations
print("\nNegative (Invalid) Shipping Days:")
print((df["ShippingDays"] < 0).sum())

print("\nNew Columns:\n")
print(
    df[
        ["Row ID", "Order Date", "Year", "Month",
         "YearMonth", "Ship Date", "ShippingDays"]
    ].head()
)

# 8. Verify cleaned dataset

print("\nFinal Dataset Dimensions:")
print(df.shape)

print("\nFinal Data Types:")
print(df.dtypes)

print("\nFinal Missing Values:")
print(df.isnull().sum())

print("\n Total Sales:")
print(round(df["Sales"].sum(), 2))

# 9. Save cleaned dataset

df.to_csv("cleaned_superstore.csv",index=False)

print("\nCleaned dataset saved successfully.")