
import pandas as pd

# VI DATA ANALYTICS
# Business Intelligence Report

df = pd.read_csv("data/sales_data.csv")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

product_sales = df.groupby("Product")["Sales"].sum()
monthly_sales = df.groupby("Month")["Sales"].sum()

best_product = product_sales.idxmax()
worst_product = product_sales.idxmin()

best_month = monthly_sales.idxmax()

profit_margin = (total_profit / total_sales) * 100

print("\n================================")
print(" VI DATA ANALYTICS")
print(" BUSINESS INTELLIGENCE REPORT")
print("================================")

print("\nTotal Revenue: Rs.", total_sales)
print("Total Profit: Rs.", total_profit)

print("\nProfit Margin:", round(profit_margin, 2), "%")

print("\nBest Selling Product:", best_product)
print("Lowest Selling Product:", worst_product)

print("Best Sales Month:", best_month)

print("\nBUSINESS RECOMMENDATIONS")

print("1. Focus on", best_product, "sales.")

print("2. Improve marketing for", worst_product)

print("3. Analyze", best_month, "sales strategy.")

print("\nReport Completed Successfully!")
