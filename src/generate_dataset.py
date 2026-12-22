
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# 1. PROJECT PATH
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = PROJECT_ROOT / "dataset" / "ecommerce_data.csv"

DATASET_PATH.parent.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. RANDOM SEED
# ==========================================

np.random.seed(42)

# ==========================================
# 3. DATASET CONFIGURATION
# ==========================================

number_of_orders = 2000

customer_ids = [
    f"CUST{i:03d}"
    for i in range(1, 301)
]

products = {
    "Electronics": {
        "Laptop": 45000,
        "Mobile": 20000,
        "Headphones": 2500,
        "Smartwatch": 5000
    },

    "Clothing": {
        "T-Shirt": 800,
        "Jeans": 1800,
        "Jacket": 3000,
        "Shoes": 2500
    },

    "Home & Kitchen": {
        "Mixer": 3500,
        "Cookware": 2000,
        "Furniture": 12000,
        "Lamp": 1500
    },

    "Books": {
        "Python Book": 600,
        "Data Science Book": 900,
        "Novel": 400,
        "Business Book": 700
    }
}

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash on Delivery",
    "Net Banking"
]

cities = [
    "Hyderabad",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Delhi",
    "Pune",
    "Kolkata",
    "Ahmedabad"
]

# ==========================================
# 4. GENERATE ORDER DATA
# ==========================================

records = []

start_date = pd.Timestamp("2025-01-01")
end_date = pd.Timestamp("2026-12-31")

date_range = (
    end_date - start_date
).days

for i in range(number_of_orders):

    order_id = f"ORD{i + 1001}"

    customer_id = np.random.choice(customer_ids)

    order_date = (
        start_date
        + pd.Timedelta(
            days=np.random.randint(0, date_range + 1)
        )
    )

    category = np.random.choice(
        list(products.keys())
    )

    product = np.random.choice(
        list(products[category].keys())
    )

    unit_price = products[category][product]

    quantity = np.random.randint(1, 6)

    total_amount = unit_price * quantity

    payment_method = np.random.choice(payment_methods)

    city = np.random.choice(cities)

    records.append({
        "Order_ID": order_id,
        "Customer_ID": customer_id,
        "Order_Date": order_date,
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Total_Amount": total_amount,
        "Payment_Method": payment_method,
        "City": city
    })

# ==========================================
# 5. CREATE DATAFRAME
# ==========================================

df = pd.DataFrame(records)

# ==========================================
# 6. SAVE DATASET
# ==========================================

df.to_csv(DATASET_PATH, index=False)

# ==========================================
# 7. DISPLAY DATASET INFORMATION
# ==========================================

print("\n--- DATASET GENERATED SUCCESSFULLY ---")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst Five Records:")
print(df.head())

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nDataset Saved At:")
print(DATASET_PATH)
