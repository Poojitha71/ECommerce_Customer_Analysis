
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import sys

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_PATH = PROJECT_ROOT / "dataset" / "ecommerce_cleaned.csv"
RFM_PATH = PROJECT_ROOT / "dataset" / "rfm_customer_segments.csv"

# ==========================================
# 3. IMPORT VISUALIZATION FUNCTIONS
# ==========================================

sys.path.append(str(PROJECT_ROOT / "src"))

from visualizations import (
    category_revenue_chart,
    monthly_revenue_chart,
    top_products_chart,
    city_revenue_chart,
    payment_method_chart,
    customer_frequency_chart
)

# ==========================================
# 4. LOAD DATA
# ==========================================

@st.cache_data
def load_data():

    data = pd.read_csv(DATA_PATH)
    rfm = pd.read_csv(RFM_PATH)

    data["Order_Date"] = pd.to_datetime(data["Order_Date"])

    return data, rfm


df, rfm = load_data()

# ==========================================
# 5. CUSTOM CSS
# ==========================================


st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F4F7FB;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5EAF2;
}

/* Dashboard title */
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #142D4E;
    letter-spacing: -0.8px;
}

/* Subtitle */
.subtitle {
    font-size: 15px;
    color: #718096;
    margin-top: 5px;
}

/* Section headings */
h2, h3 {
    color: #193B63 !important;
    font-weight: 700 !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px 18px;
    border-radius: 14px;
    border: 1px solid #E6ECF3;
    box-shadow: 0 3px 12px rgba(20, 45, 78, 0.04);
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #718096 !important;
    font-size: 13px;
    font-weight: 600;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #142D4E !important;
    font-size: 25px;
    font-weight: 800;
}

/* Buttons */
.stDownloadButton button {
    background-color: #087F8C;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 18px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background-color: #06636D;
    color: white;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #E5EAF2;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #E5EAF2;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2 {
    color: #142D4E;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 6. PROFESSIONAL DASHBOARD HEADER
# ==========================================

st.markdown(
"""
<div style="
background: linear-gradient(120deg, #142D4E, #087F8C);
padding: 28px 32px;
border-radius: 16px;
margin-bottom: 22px;
">

<p style="
color: #B9E6E8;
font-size: 12px;
font-weight: 700;
letter-spacing: 2px;
margin: 0;
">
BUSINESS INTELLIGENCE
</p>

<h1 style="
color: white;
font-size: 32px;
margin: 8px 0;
">
E-Commerce Analytics
</h1>

<p style="
color: #E1F2F3;
font-size: 14px;
margin: 0;
">
Understand sales performance, customer behaviour
and purchasing patterns.
</p>

</div>
""",
unsafe_allow_html=True
)

# ==========================================
# DATASET INFORMATION
# ==========================================

info_col1, info_col2, info_col3 = st.columns(3)

info_col1.caption(
    "📅 Data Period: "
    + df["Order_Date"].min().strftime("%d %b %Y")
    + " – "
    + df["Order_Date"].max().strftime("%d %b %Y")
)

info_col2.caption(
    f"📦 Total Transactions: {len(df):,}"
)

info_col3.caption(
    f"👥 Total Customers: {df['Customer_ID'].nunique():,}"
)

st.divider()

# ==========================================
# 7. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")
st.sidebar.caption("Customize your analysis")

# Date filter
min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Category filter
categories = sorted(df["Category"].unique())

selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

# City filter
cities = sorted(df["City"].unique())

selected_cities = st.sidebar.multiselect(
    "Select City",
    cities,
    default=cities
)

# Payment filter
payment_methods = sorted(df["Payment_Method"].unique())

selected_payments = st.sidebar.multiselect(
    "Select Payment Method",
    payment_methods,
    default=payment_methods
)

# ==========================================
# 8. APPLY FILTERS
# ==========================================

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates

else:
    start_date = selected_dates
    end_date = selected_dates

filtered_df = df[
    (df["Order_Date"].dt.date >= start_date)
    & (df["Order_Date"].dt.date <= end_date)
    & (df["Category"].isin(selected_categories))
    & (df["City"].isin(selected_cities))
    & (df["Payment_Method"].isin(selected_payments))
].copy()


# ==========================================
# 9. FILTER SUMMARY
# ==========================================

st.sidebar.divider()

st.sidebar.metric(
    "Filtered Orders",
    filtered_df["Order_ID"].nunique()
)

st.sidebar.caption(
    f"Showing {len(filtered_df):,} transaction records"
)


# ==========================================
# 10. KPI CALCULATIONS
# ==========================================

total_revenue = filtered_df["Total_Amount"].sum()

total_orders = filtered_df["Order_ID"].nunique()

total_customers = filtered_df["Customer_ID"].nunique()

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

total_units = filtered_df["Quantity"].sum()

# ==========================================
# 11. KPI CARDS
# ==========================================

st.divider()

st.subheader("Business Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Unique Customers",
    f"{total_customers:,}"
)

col4.metric(
    "Average Order Value",
    f"₹{average_order_value:,.0f}"
)

col5.metric(
    "Units Sold",
    f"{total_units:,}"
)


# ==========================================
# 12. DYNAMIC BUSINESS INSIGHTS
# ==========================================

st.divider()

st.subheader("Business Highlights")

if not filtered_df.empty:

    top_product = (
        filtered_df.groupby("Product")["Total_Amount"]
        .sum()
        .idxmax()
    )

    top_category = (
        filtered_df.groupby("Category")["Total_Amount"]
        .sum()
        .idxmax()
    )

    top_city = (
        filtered_df.groupby("City")["Total_Amount"]
        .sum()
        .idxmax()
    )

    insight_col1, insight_col2, insight_col3 = st.columns(3)

    insight_col1.metric(
        "Top Revenue Product",
        top_product
    )

    insight_col2.metric(
        "Top Revenue Category",
        top_category
    )

    insight_col3.metric(
        "Top Revenue City",
        top_city
    )

else:
    st.info("No business insights available for the selected filters.")


# ==========================================
# 12. SALES PERFORMANCE CHARTS
# ==========================================

st.divider()

st.subheader("Sales Performance")

# First row
chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.plotly_chart(
        category_revenue_chart(filtered_df),
        use_container_width=True,
        key="category_revenue"
    )

with chart_col2:

    st.plotly_chart(
        monthly_revenue_chart(filtered_df),
        use_container_width=True,
        key="monthly_revenue"
    )

# Second row
chart_col3, chart_col4 = st.columns(2)

with chart_col3:

    st.plotly_chart(
        top_products_chart(filtered_df),
        use_container_width=True,
        key="top_products"
    )

with chart_col4:

    st.plotly_chart(
        city_revenue_chart(filtered_df),
        use_container_width=True,
        key="city_revenue"
    )


# ==========================================
# 13. CUSTOMER BEHAVIOUR ANALYSIS
# ==========================================

st.divider()

st.subheader("Customer & Payment Insights")

# First row
behaviour_col1, behaviour_col2 = st.columns(2)

with behaviour_col1:

    st.plotly_chart(
        payment_method_chart(filtered_df),
        use_container_width=True,
        key="payment_method"
    )

with behaviour_col2:

    st.plotly_chart(
        customer_frequency_chart(filtered_df),
        use_container_width=True,
        key="customer_frequency"
    )

# ==========================================
# 14. RFM CUSTOMER SEGMENTATION
# ==========================================

st.divider()

st.subheader("RFM Customer Segmentation")

# Get customers present in filtered transactions
filtered_customer_ids = filtered_df["Customer_ID"].unique()

filtered_rfm = rfm[
    rfm["Customer_ID"].isin(filtered_customer_ids)
].copy()

segment_summary = (
    filtered_rfm.groupby("Customer_Segment")
    .agg(
        Customer_Count=("Customer_ID", "count"),
        Average_Recency=("Recency", "mean"),
        Average_Frequency=("Frequency", "mean"),
        Total_Revenue=("Monetary", "sum")
    )
    .reset_index()
    .sort_values("Customer_Count", ascending=False)
)

rfm_col1, rfm_col2 = st.columns(2)

with rfm_col1:

    fig_segment = px.pie(
        segment_summary,
        names="Customer_Segment",
        values="Customer_Count",
        hole=0.5,
        title="Customer Distribution by Segment"
    )

    fig_segment.update_layout(template="plotly_white")

    st.plotly_chart(
        fig_segment,
        use_container_width=True,
        key="rfm_segment_pie"
    )

with rfm_col2:

    fig_revenue = px.bar(
        segment_summary,
        x="Customer_Segment",
        y="Total_Revenue",
        title="Revenue by Customer Segment",
        text_auto=".2s"
    )

    fig_revenue.update_layout(
        template="plotly_white",
        xaxis_title="Customer Segment",
        yaxis_title="Revenue (₹)"
    )

    st.plotly_chart(
        fig_revenue,
        use_container_width=True,
        key="rfm_segment_revenue"
    )

# ==========================================
# 15. RFM SUMMARY TABLE
# ==========================================

st.subheader("Customer Segment Details")

st.dataframe(
    segment_summary,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 16. CUSTOMER RFM DETAILS
# ==========================================

st.divider()

st.subheader("Customer RFM Details")

customer_details = filtered_rfm.reset_index()

st.dataframe(
    customer_details[
        [
            "Customer_ID",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Score",
            "Customer_Segment"
        ]
    ],
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 17. ORDER TRANSACTION DETAILS
# ==========================================

st.divider()

st.subheader("Order Transaction Details")

st.dataframe(
    filtered_df.sort_values(
        "Order_Date",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 18. DOWNLOAD REPORTS
# ==========================================

st.divider()

st.subheader("Download Reports")

download_col1, download_col2 = st.columns(2)

with download_col1:

    order_csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Orders",
        data=order_csv,
        file_name="filtered_ecommerce_orders.csv",
        mime="text/csv",
        key="download_orders"
    )

with download_col2:

    rfm_csv = customer_details.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Customer RFM Report",
        data=rfm_csv,
        file_name="customer_rfm_report.csv",
        mime="text/csv",
        key="download_rfm"
    )

# ==========================================
# 19. FOOTER
# ==========================================

st.divider()

st.caption(
    "E-Commerce Customer Analysis | Built with Python, "
    "Pandas, Plotly & Streamlit"
)

st.caption(
    "Note: This project uses a synthetic dataset "
    "for educational and portfolio purposes."
)