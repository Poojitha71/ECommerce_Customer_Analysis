
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD DATA
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "dataset" / "ecommerce_cleaned.csv"

df = pd.read_csv(DATA_PATH)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# ==========================================
# 2. SET ANALYSIS DATE
# ==========================================

analysis_date = df["Order_Date"].max() + pd.Timedelta(days=1)

# ==========================================
# 3. CALCULATE RFM METRICS
# ==========================================

rfm = df.groupby("Customer_ID").agg(
    Recency=("Order_Date", lambda x: (analysis_date - x.max()).days),
    Frequency=("Order_ID", "nunique"),
    Monetary=("Total_Amount", "sum")
)

print("\n========== RFM METRICS ==========")
print(rfm.head(10))

# ==========================================
# 4. CALCULATE RFM SCORES
# ==========================================

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# ==========================================
# 5. COMBINE RFM SCORES
# ==========================================

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

# ==========================================
# 6. CUSTOMER SEGMENTATION
# ==========================================

def segment_customer(row):

    if row["R_Score"] >= 4 and row["F_Score"] >= 4:
        return "Loyal Customers"

    elif row["R_Score"] >= 4 and row["M_Score"] >= 4:
        return "Big Spenders"

    elif row["R_Score"] >= 4:
        return "Recent Customers"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 4:
        return "At Risk"

    elif row["R_Score"] <= 2:
        return "Lost Customers"

    else:
        return "Potential Customers"


rfm["Customer_Segment"] = rfm.apply(
    segment_customer,
    axis=1
)

# ==========================================
# 7. SEGMENT SUMMARY
# ==========================================

segment_summary = (
    rfm.groupby("Customer_Segment", observed=True)
    .agg(
        Customer_Count=("Recency", "count"),
        Average_Recency=("Recency", "mean"),
        Average_Frequency=("Frequency", "mean"),
        Total_Revenue=("Monetary", "sum")
    )
    .sort_values("Customer_Count", ascending=False)
)

print("\n========== CUSTOMER SEGMENTS ==========")
print(segment_summary)

# ==========================================
# 8. SAVE RFM DATA
# ==========================================

OUTPUT_PATH = PROJECT_ROOT / "dataset" / "rfm_customer_segments.csv"

rfm.to_csv(OUTPUT_PATH)

print("\nRFM analysis completed!")
print("Saved at:", OUTPUT_PATH)
print("Total customers segmented:", len(rfm))
