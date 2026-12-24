
import pandas as pd

# VI DATA ANALYTICS
# ADVANCED BUSINESS ANALYSIS

df = pd.read_csv("data/clean_sales_data.csv")

print("\nVI DATA ANALYTICS")
print("ADVANCED BUSINESS REPORT")
print("==========================")

# Monthly Revenue - Correct Order
month_order = ["January", "February", "March"]

monthly = (
    df.groupby("Month")["Sales"]
    .sum()
    .reindex(month_order)
)

print("\nMonthly Revenue:")
print(monthly)

# Revenue Growth
growth = monthly.pct_change() * 100

print("\nMonthly Revenue Growth (%):")
print(growth.round(2))

# Product Profit
product_profit = df.groupby("Product")["Profit"].sum()

print("\nProduct Wise Profit:")
print(product_profit)

# Product Profit Margin
product_data = df.groupby("Product")[["Sales", "Profit"]].sum()

product_data["Profit Margin (%)"] = (
    product_data["Profit"] / product_data["Sales"] * 100
)

print("\nProduct Profit Margin:")
print(product_data.round(2))

# Best Profit Product
best_profit = product_profit.idxmax()

print("\nMost Profitable Product:", best_profit)

print("\nAdvanced Analysis Completed!")
