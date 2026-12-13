
import pandas as pd
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset folder
RAW_DIR = BASE_DIR / "data" / "raw"

# Output folder
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# All important datasets
files = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "categories": "product_category_name_translation.csv"
}

profiles = []

print("=" * 60)
print("       E-COMMERCE 360 BUSINESS INTELLIGENCE")
print("=" * 60)

for table_name, filename in files.items():

    file_path = RAW_DIR / filename

    print(f"\nLoading: {table_name}")

    # Check file exists
    if not file_path.exists():
        print("ERROR: File not found:", filename)
        continue

    # Read CSV using Pandas
    df = pd.read_csv(file_path)

    print("\nDataset:", table_name)
    print("Total Rows:", df.shape[0])
    print("Total Columns:", df.shape[1])

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nFirst 5 Records:")
    print(df.head())

    # Generate data profile
    for column in df.columns:

        profiles.append({
            "table_name": table_name,
            "column_name": column,
            "data_type": str(df[column].dtype),
            "missing_values": df[column].isnull().sum(),
            "unique_values": df[column].nunique()
        })

# Convert profiles into DataFrame
profile_df = pd.DataFrame(profiles)

# Save profiling report
profile_df.to_csv(
    OUTPUT_DIR / "data_profile.csv",
    index=False
)

print("\n" + "=" * 60)
print("DATA PROFILING COMPLETED SUCCESSFULLY!")
print("Report saved in data/processed/data_profile.csv")
print("=" * 60)
