
import pandas as pd
import matplotlib.pyplot as plt

# VI DATA ANALYTICS
# Professional Business Dashboard

df = pd.read_csv("data/sales_data.csv")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

product_sales = df.groupby("Product")["Sales"].sum()
monthly_sales = df.groupby("Month")["Sales"].sum()
product_profit = df.groupby("Product")["Profit"].sum()

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

fig.suptitle(
    "VI DATA ANALYTICS - BUSINESS DASHBOARD",
    fontsize=17,
    fontweight="bold"
)

# 1. Product Sales
product_sales.plot(
    kind="bar",
    ax=axes[0, 0],
    title="Product Wise Sales"
)

# 2. Monthly Sales
monthly_sales.plot(
    kind="line",
    marker="o",
    ax=axes[0, 1],
    title="Monthly Sales Trend"
)

# 3. Product Profit
product_profit.plot(
    kind="bar",
    ax=axes[1, 0],
    title="Product Wise Profit"
)

# 4. Sales vs Profit
axes[1, 1].bar(
    ["Sales", "Profit"],
    [total_sales, total_profit]
)

axes[1, 1].set_title("Sales vs Profit")

for ax in axes.flat:
    ax.set_ylabel("Amount (Rs.)")
    ax.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "reports/professional_dashboard.png",
    dpi=200
)

print("Professional Dashboard Created Successfully!")
print("Total Sales:", total_sales)
print("Total Profit:", total_profit)

plt.close()
