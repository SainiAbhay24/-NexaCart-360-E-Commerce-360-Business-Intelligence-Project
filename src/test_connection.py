
import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Load environment variables
load_dotenv()

# Database connection details
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

# Create database engine
engine = create_engine(connection_url)

try:
    with engine.connect() as connection:

        result = connection.execute(
            text("""
                SELECT
                    current_database() AS database_name,
                    current_user AS connected_user,
                    version() AS postgresql_version;
            """)
        )

        # Display result
        df = pd.DataFrame(
            result.fetchall(),
            columns=result.keys()
        )

        print("\nDATABASE CONNECTION SUCCESSFUL!")
        print(df.to_string(index=False))

except Exception as error:
    print("Database connection failed!")
    print("Error:", error)

finally:
    engine.dispose()
