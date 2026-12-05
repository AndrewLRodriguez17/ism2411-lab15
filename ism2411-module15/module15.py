import os

import pandas as pd

# Exercise 1

df = pd.read_csv("clean_sales.csv", parse_dates=['order_date'])

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = (df["order_date"].dt.month)

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))


by_region = (df.groupby("region")["revenue"].sum().reset_index()
             .sort_values('revenue', ascending=False))

print(by_region)

os.makedirs("charts", exist_ok=True)

import matplotlib.pyplot as plt
plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color='#08a42c')
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

# Exercise 2

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

peak_month = monthly_revenue.idxmax()
average_revenue = monthly_revenue.mean()

percent_above_average = (
    (monthly_revenue.max() - average_revenue) / average_revenue) * 100

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker='o', color='#08a42c')

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.grid()
plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue_trend.png", dpi=150)
plt.show()

print("Peak Month:", peak_month)
print("Peak Revenue:", monthly_revenue.max())
print("Average Revenue:", average_revenue)
print("Percent Above Average:", percent_above_average)

# Exercise 3
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=30, color='#08a42c')

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

print("Mean Order Size:", mean_order)
print("Median Order Size:", median_order)


# Exercise 4 Own Question
# Which day of the week generates the most revenue?

df["day_of_week"] = df["order_date"].dt.day_name()

day_order = [
    "Monday", "Tuesday", "Wednesday", 
"Thursday", "Friday", "Saturday", "Sunday"
]

daily_revenue = df.groupby("day_of_week")["revenue"].sum()
daily_revenue = daily_revenue.reindex(day_order, fill_value=0)

plt.figure(figsize=(10, 5))
plt.bar(daily_revenue.index, daily_revenue.values, color='#08a42c')

plt.title("Revenue by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_revenue_by_day.png", dpi=150)
plt.show()

print("Highest Revenue Day:", daily_revenue)

# Exercise 5
import seaborn as sns

monthly_revenue_df = (
    df.groupby("month", as_index=False)["revenue"].sum()
)

monthly_revenue_df = (
    monthly_revenue_df.set_index("month")
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

plt.figure(figsize=(10, 5))

sns.lineplot(
    data=monthly_revenue_df,
    x="month",
    y="revenue",
    marker='o',
)

plt.title("Monthly Revenue Trend - Seaborn")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue_trend_seaborn.png", dpi=150)
plt.show()

# Exercise 6

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size"),
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / 
    region_summary["order_count"]
)

print(region_summary)

most_orders_region = region_summary["order_count"].idxmax()
highest_revenue_region = (
    region_summary["average_order_value"].idxmax()
)

print("Region with the most orders:", most_orders_region)
print("Region with the highest average order value:", highest_revenue_region)