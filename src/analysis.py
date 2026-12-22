
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD CLEANED DATA
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "dataset" / "ecommerce_cleaned.csv"

df = pd.read_csv(DATA_PATH)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# ==========================================
# 2. GENERAL BUSINESS METRICS
# ==========================================

total_revenue = df["Total_Amount"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
total_products = df["Product"].nunique()
total_units = df["Quantity"].sum()

average_order_value = total_revenue / total_orders

print("\n========== BUSINESS OVERVIEW ==========")

print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Unique Customers: {total_customers}")
print(f"Unique Products: {total_products}")
print(f"Total Units Sold: {total_units}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")

# ==========================================
# 3. CATEGORY-WISE REVENUE
# ==========================================

category_revenue = (
    df.groupby("Category")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CATEGORY-WISE REVENUE ==========")
print(category_revenue)

# ==========================================
# 4. PRODUCT-WISE SALES
# ==========================================

product_sales = (
    df.groupby("Product")
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Total_Amount", "sum")
    )
    .sort_values("Total_Revenue", ascending=False)
)

print("\n========== PRODUCT PERFORMANCE ==========")
print(product_sales)

# ==========================================
# 5. CITY-WISE REVENUE
# ==========================================

city_revenue = (
    df.groupby("City")["Total_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CITY-WISE REVENUE ==========")
print(city_revenue)

# ==========================================
# 6. REPEAT CUSTOMER ANALYSIS
# ==========================================

customer_orders = (
    df.groupby("Customer_ID")["Order_ID"]
    .nunique()
    .sort_values(ascending=False)
)

repeat_customers = customer_orders[customer_orders > 1]

print("\n========== CUSTOMER ANALYSIS ==========")
print("Customers with multiple orders:", len(repeat_customers))
print("Customers with one order:", (customer_orders == 1).sum())

print("\nTop 10 Customers by Order Count:")
print(customer_orders.head(10))

# ==========================================
# 7. MONTHLY REVENUE
# ==========================================

df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_revenue = (
    df.groupby("Month")["Total_Amount"]
    .sum()
    .sort_index()
)

print("\n========== MONTHLY REVENUE ==========")
print(monthly_revenue)

# ==========================================
# 8. PAYMENT METHOD ANALYSIS
# ==========================================

payment_analysis = (
    df.groupby("Payment_Method")
    .agg(
        Total_Orders=("Order_ID", "nunique"),
        Total_Revenue=("Total_Amount", "sum")
    )
    .sort_values("Total_Revenue", ascending=False)
)

print("\n========== PAYMENT ANALYSIS ==========")
print(payment_analysis)

# ==========================================
# 9. FINAL SUMMARY
# ==========================================

print("\n========== ANALYSIS COMPLETED ==========")
