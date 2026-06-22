import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# VISUAL STYLE SETTINGS
# ==========================================

plt.rcParams["font.family"] = "Segoe UI"
plt.rcParams["font.size"] = 11

pastel_colors = [
    "#D7C6F5",  # Lavender
    "#F8C8DC",  # Pink
    "#D6EAF8",  # Blue
    "#CDEAC0",  # Green
    "#F9E79F",  # Yellow
    "#FFDAB9"   # Peach
]

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv(
    "data/archive/Sample_Superstore.csv",
    encoding="latin1"
)

# ==========================================
# DATA EXPLORATION
# ==========================================

print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Result:
# No missing values found.
# No duplicate rows found.
# Dataset is suitable for analysis.

# ==========================================
# SALES BY CATEGORY
# ==========================================

# 1. Which product categories generate the highest sales?
sales_by_category = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(
    f"\nThe product categories that generate the most sales are:\n{sales_by_category}"
)

plt.figure(figsize=(9, 6))

sales_by_category.plot(
    kind="bar",
    color=pastel_colors[:3]
)

plt.title(
    "Sales by Category",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/sales_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# TOP PRODUCTS
# ==========================================

# 2. What are the top-selling products by quantity?
top_products = (
    df.groupby("Product Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Best-Selling Products:")
print(top_products.head(10))

top_5 = top_products.head(5)

plt.figure(figsize=(10, 6))

top_5.plot(
    kind="bar",
    color=pastel_colors[:5]
)

plt.title(
    "Top 5 Best-Selling Products",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Product")
plt.ylabel("Units Sold")

plt.xticks(rotation=25)

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/top_products.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# SALES BY REGION
# ==========================================

# 3. Which regions generate the most revenue?
sales_by_region = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales by Region:")
print(sales_by_region)

# ==========================================
# TOP CUSTOMERS
# ==========================================

# 4. Who are the top customers by sales?
top_customers = (
    df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Customers by Sales:")
print(top_customers.head(10))

# ==========================================
# SALES BY STATE
# ==========================================

# 5. Which states generate the highest sales?
sales_by_state = (
    df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 States by Sales:")
print(sales_by_state.head(10))

# ==========================================
# MONTHLY SALES TREND
# ==========================================

# 6. What is the monthly sales trend?
df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
)

print("\nMonthly Sales Trend:")
print(monthly_sales)

plt.figure(figsize=(12, 6))

monthly_sales.plot(
    kind="line",
    color="#D7C6F5",
    linewidth=3
)

plt.title(
    "Monthly Sales Trend",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/monthly_sales_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()