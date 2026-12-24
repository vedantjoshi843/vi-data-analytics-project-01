import pandas as pd

# VI DATA ANALYTICS
# DATA CLEANING PROJECT

df = pd.read_csv("data/sales_data.csv")

print("VI DATA ANALYTICS")
print("DATA QUALITY REPORT")

print("\nOriginal Data:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove missing records
df = df.dropna()

# Save Clean Data
df.to_csv("data/clean_sales_data.csv", index=False)

print("\nClean Data Saved Successfully!")
print("Total Records:", len(df))
