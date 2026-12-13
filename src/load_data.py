
import os
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# Line 13 nu is naal replace karo:
load_dotenv(BASE_DIR / ".env", override=True)

# PostgreSQL connection
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# Cleaned datasets
files = {
    "stg_customers": "customers_clean.csv",
    "stg_orders": "orders_clean.csv",
    "stg_order_items": "order_items_clean.csv",
    "stg_payments": "payments_clean.csv",
    "stg_reviews": "reviews_clean.csv",
    "stg_products": "products_clean.csv",
    "stg_sellers": "sellers_clean.csv",
    "stg_categories": "categories_clean.csv"
}

try:
    # Create staging schema
    with engine.begin() as connection:
        connection.execute(
            text("CREATE SCHEMA IF NOT EXISTS staging")
        )

    print("=" * 55)
    print("   E-COMMERCE DATA LOADING")
    print("=" * 55)

    for table_name, filename in files.items():

        file_path = DATA_DIR / filename

        if not file_path.exists():
            print(f"File not found: {filename}")
            continue

        # Read cleaned CSV
        df = pd.read_csv(file_path)

        # Convert date columns automatically
        for column in df.columns:
            if "timestamp" in column or column.endswith("_date"):
                df[column] = pd.to_datetime(
                    df[column],
                    errors="coerce"
                )

        # Load into PostgreSQL
        df.to_sql(
            name=table_name,
            con=engine,
            schema="staging",
            if_exists="replace",
            index=False,
            chunksize=1000
        )

        print(
            f"Loaded {table_name}: "
            f"{len(df):,} rows"
        )

    print("\nALL DATASETS LOADED SUCCESSFULLY!")

except Exception as error:
    print("\nDATA LOADING FAILED!")
    print("Error:", error)

finally:
    engine.dispose()
