
import pandas as pd
import matplotlib.pyplot as plt

# VI DATA ANALYTICS
# Project 01: Sales Performance Analysis

data = {
    "Product": [
        "Laptop", "Mobile", "Tablet",
        "Laptop", "Mobile", "Tablet",
        "Laptop", "Mobile", "Tablet"
    ],

    "Category": [
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Electronics", "Electronics"
    ],

    "Month": [
        "January", "January", "January",
        "February", "February", "February",
        "March", "March", "March"
    ],

    "Sales": [
        50000, 30000, 15000,
        60000, 35000, 18000,
        70000, 40000, 20000
    ],

    "Profit": [
        10000, 6000, 3000,
        12000, 7000, 4000,
        15000, 9000, 5000
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Total Business Performance
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\n===== VI DATA ANALYTICS =====")
print("SALES PERFORMANCE REPORT")
print("============================")

print("Total Sales: Rs.", total_sales)
print("Total Profit: Rs.", total_profit)

# Product Analysis
print("\nProduct Wise Sales:")
print(df.groupby("Product")["Sales"].sum())

# Monthly Analysis
print("\nMonthly Sales:")
monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)

# Top Selling Product
top_product = df.groupby("Product")["Sales"].sum().idxmax()

print("\nTop Selling Product:", top_product)

# Profit Percentage
profit_percentage = (total_profit / total_sales) * 100

print("\nProfit Margin:", round(profit_percentage, 2), "%")

# Save Report
df.to_csv("data/sales_data.csv", index=False)

# Create Sales Chart
monthly_sales.plot(kind="bar", title="Monthly Sales Analysis")

plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.tight_layout()

plt.savefig("reports/monthly_sales.png")

print("\nProject Completed Successfully!")
