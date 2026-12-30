
# Step 1: Data Retrieval

import pandas as pd

# 1. Import the dataset
df = pd.read_csv("Superstore Sales.csv")

# 2. Display the first five rows
print("First Five Rows:")
print(df.head())

# 3. Display dataset dimensions
print("\nDataset Dimensions:")
print(df.shape)

# 4. Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# 5. Display data types
print("\nData Types:")
print(df.dtypes)
