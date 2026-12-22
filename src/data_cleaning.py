
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "dataset" / "ecommerce_data.csv"

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(DATA_PATH)

print("\n--- ORIGINAL DATASET ---")
print("Shape:", df.shape)

# ==========================================
# 3. CHECK DATA TYPES
# ==========================================

print("\n--- DATA TYPES ---")
print(df.dtypes)

# Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# ==========================================
# 4. CHECK MISSING VALUES
# ==========================================

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# ==========================================
# 5. CHECK DUPLICATES
# ==========================================

print("\n--- DUPLICATE RECORDS ---")
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# ==========================================
# 6. VALIDATE DATA
# ==========================================

print("\n--- DATA VALIDATION ---")

print("Invalid quantities:", (df["Quantity"] <= 0).sum())
print("Invalid prices:", (df["Unit_Price"] <= 0).sum())
print("Invalid amounts:", (df["Total_Amount"] <= 0).sum())

# Check total amount calculation
expected_amount = df["Quantity"] * df["Unit_Price"]

print(
    "Incorrect total amounts:",
    (df["Total_Amount"] != expected_amount).sum()
)

# ==========================================
# 7. SAVE CLEANED DATASET
# ==========================================

CLEANED_PATH = PROJECT_ROOT / "dataset" / "ecommerce_cleaned.csv"

df.to_csv(CLEANED_PATH, index=False)

print("\n--- CLEANING COMPLETED ---")
print("Final Shape:", df.shape)
print("Saved At:", CLEANED_PATH)
