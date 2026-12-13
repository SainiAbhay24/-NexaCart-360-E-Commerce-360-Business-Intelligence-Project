
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Dataset configuration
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

# Date columns requiring conversion
date_columns = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "reviews": [
        "review_creation_date",
        "review_answer_timestamp"
    ]
}

quality_report = []

print("=" * 60)
print("       E-COMMERCE 360 - DATA CLEANING")
print("=" * 60)

for table_name, filename in files.items():

    file_path = RAW_DIR / filename

    if not file_path.exists():
        print(f"File missing: {filename}")
        continue

    # EXTRACT
    df = pd.read_csv(file_path, low_memory=False)

    original_rows = len(df)

    print(f"\nProcessing: {table_name}")

    # Check exact duplicate records
    duplicate_count = df.duplicated().sum()

    # TRANSFORM
    # Remove only exact duplicate rows
    df = df.drop_duplicates().copy()

    # Convert date columns
    if table_name in date_columns:

        for column in date_columns[table_name]:

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

    # Preserve missing values for investigation.
    # Do not blindly replace missing values.

    # LOAD - Save cleaned CSV
    output_file = OUTPUT_DIR / f"{table_name}_clean.csv"

    df.to_csv(output_file, index=False)

    print("Original rows:", original_rows)
    print("Duplicates removed:", duplicate_count)
    print("Final rows:", len(df))
    print("Missing values:", df.isnull().sum().sum())
    print("Saved:", output_file.name)

    # Quality report
    quality_report.append({
        "table_name": table_name,
        "original_rows": original_rows,
        "duplicates_removed": duplicate_count,
        "cleaned_rows": len(df),
        "missing_values_remaining": df.isnull().sum().sum()
    })

# Save quality report
report_df = pd.DataFrame(quality_report)

report_df.to_csv(
    OUTPUT_DIR / "cleaning_report.csv",
    index=False
)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED!")
print("Cleaning report saved successfully.")
print("=" * 60)
