
# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
# Name: Noah Simmons

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set up folders
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
CHARTS_DIR = BASE_DIR / "charts"
CHARTS_DIR.mkdir(exist_ok=True)

# Load the sales data
df = pd.read_csv(DATA_DIR / "clean_sales.csv")

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

print("DATA PREVIEW")
print(df.head())
print("\nDATA INFORMATION")
print(df.info())

# --------------------------------------------------
# Q1: Total Revenue by Region
# --------------------------------------------------

revenue_by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("\nQ1: REVENUE BY REGION")
print(revenue_by_region)

top_region = revenue_by_region.iloc[0]
print(
    f"The region with the highest revenue is {top_region['region']} "
    f"with ${top_region['revenue']:,.2f}."
)

plt.figure(figsize=(9, 5))
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(CHARTS_DIR / "q1_revenue_by_region.png")
plt.close()


# --------------------------------------------------
# Q2: Monthly Revenue Trend
# --------------------------------------------------

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

monthly_revenue.columns = ["month", "revenue"]

average_monthly_revenue = monthly_revenue["revenue"].mean()
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
percentage_above_average = (
    (peak_month["revenue"] - average_monthly_revenue)
    / average_monthly_revenue
) * 100

month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

print("\nQ2: MONTHLY REVENUE")
print(monthly_revenue)
print(
    f"Peak revenue occurred in {month_names[int(peak_month['month']) - 1]}, "
    f"which was {percentage_above_average:.2f}% above the average month."
)

plt.figure(figsize=(10, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o"
)
plt.xticks(range(1, 13), month_names)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(CHARTS_DIR / "q2_monthly_trend.png")
plt.close()


# --------------------------------------------------
# Q3: Order Size Distribution
# --------------------------------------------------

median_revenue = df["revenue"].median()
mean_revenue = df["revenue"].mean()

print("\nQ3: ORDER SIZE DISTRIBUTION")
print(f"Median order revenue: ${median_revenue:,.2f}")
print(f"Mean order revenue: ${mean_revenue:,.2f}")

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, edgecolor="black")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(CHARTS_DIR / "q3_order_distribution.png")
plt.close()


# --------------------------------------------------
# Q4: Custom Business Question
# Which product category generates the most revenue?
# A bar chart makes it easy to compare categories.
# --------------------------------------------------

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("\nQ4: REVENUE BY CATEGORY")
print(category_revenue)

top_category = category_revenue.iloc[0]
print(
    f"The category with the highest revenue is {top_category['product_category']} "
    f"with ${top_category['revenue']:,.2f}."
)

plt.figure(figsize=(9, 5))
plt.bar(category_revenue["product_category"], category_revenue["revenue"])
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "q4_custom.png")
plt.close()


# --------------------------------------------------
# Q5: Seaborn Chart
# Re-create the regional revenue chart using Seaborn.
# Seaborn provides built-in styling and a cleaner default appearance.
# --------------------------------------------------

plt.figure(figsize=(9, 5))
sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue"
)
plt.title("Regional Revenue Using Seaborn")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(CHARTS_DIR / "q5_seaborn.png")
plt.close()

print("\nQ5: Seaborn provides built-in styling and a cleaner default appearance compared with the basic Matplotlib chart.")


# --------------------------------------------------
# Q6: Aggregation Using .agg()
# --------------------------------------------------

region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count"),
        average_order_value=("revenue", "mean")
    )
    .reset_index()
)

print("\nQ6: REGIONAL SUMMARY")
print(region_summary)

most_orders = region_summary.loc[region_summary["order_count"].idxmax()]
highest_average = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print(
    f"The region with the most orders is {most_orders['region']} "
    f"with {most_orders['order_count']} orders."
)
print(
    f"The region with the highest average order value is "
    f"{highest_average['region']} "
    f"with ${highest_average['average_order_value']:,.2f}."
)

print("\nAll charts have been saved in the charts folder.")
