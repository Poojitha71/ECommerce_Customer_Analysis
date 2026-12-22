
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "dataset" / "ecommerce_cleaned.csv"

df = pd.read_csv(DATA_PATH)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)


# ==========================================
# 2. CATEGORY REVENUE CHART
# ==========================================

def category_revenue_chart(data):

    category_data = (
        data.groupby("Category", as_index=False)["Total_Amount"]
        .sum()
        .sort_values("Total_Amount", ascending=False)
    )

    fig = px.bar(
        category_data,
        x="Category",
        y="Total_Amount",
        title="Revenue by Category",
        text_auto=".2s"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Category",
        yaxis_title="Revenue (₹)"
    )

    return fig


# ==========================================
# 3. MONTHLY REVENUE TREND
# ==========================================


def monthly_revenue_chart(data):

    chart_data = data.copy()

    chart_data["Month"] = (
        chart_data["Order_Date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_data = (
        chart_data.groupby("Month", as_index=False)["Total_Amount"]
        .sum()
        .sort_values("Month")
    )

    fig = px.line(
        monthly_data,
        x="Month",
        y="Total_Amount",
        title="Monthly Revenue Trend",
        markers=True
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Month",
        yaxis_title="Revenue (₹)"
    )

    return fig

# ==========================================
# 4. TOP PRODUCTS CHART
# ==========================================

def top_products_chart(data):

    product_data = (
        data.groupby("Product", as_index=False)["Total_Amount"]
        .sum()
        .sort_values("Total_Amount", ascending=False)
        .head(10)
    )

    fig = px.bar(
        product_data,
        x="Total_Amount",
        y="Product",
        orientation="h",
        title="Top 10 Products by Revenue"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Revenue (₹)",
        yaxis_title="Product",
        yaxis={"categoryorder": "total ascending"}
    )

    return fig


# ==========================================
# 5. CITY REVENUE CHART
# ==========================================

def city_revenue_chart(data):

    city_data = (
        data.groupby("City", as_index=False)["Total_Amount"]
        .sum()
        .sort_values("Total_Amount", ascending=False)
    )

    fig = px.bar(
        city_data,
        x="City",
        y="Total_Amount",
        title="Revenue by City",
        color="City"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="City",
        yaxis_title="Revenue (₹)",
        showlegend=False
    )

    return fig


# ==========================================
# 6. PAYMENT METHOD CHART
# ==========================================

def payment_method_chart(data):

    payment_data = (
        data.groupby("Payment_Method", as_index=False)
        .agg(Total_Revenue=("Total_Amount", "sum"))
    )

    fig = px.pie(
        payment_data,
        names="Payment_Method",
        values="Total_Revenue",
        title="Revenue by Payment Method",
        hole=0.45
    )

    fig.update_layout(template="plotly_white")

    return fig


# ==========================================
# 7. CUSTOMER ORDER FREQUENCY
# ==========================================

def customer_frequency_chart(data):

    customer_data = (
        data.groupby("Customer_ID")["Order_ID"]
        .nunique()
        .reset_index(name="Order_Count")
    )

    frequency_data = (
        customer_data["Order_Count"]
        .value_counts()
        .reset_index()
    )

    frequency_data.columns = ["Order_Count", "Customer_Count"]

    frequency_data = frequency_data.sort_values("Order_Count")

    fig = px.bar(
        frequency_data,
        x="Order_Count",
        y="Customer_Count",
        title="Customer Order Frequency"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Number of Orders",
        yaxis_title="Number of Customers"
    )

    return fig
