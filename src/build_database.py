
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DATABASE_DIR = BASE_DIR / "data"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATABASE_DIR / "adventureworks.duckdb"

con = duckdb.connect(str(DB_PATH))

datasets = {
    "sales": "sales_cleaned.csv",
    "customers": "customer_cleaned.csv",
    "products": "product_cleaned.csv",
    "calendar": "AdventureWorks Calendar_cleaned.csv",
    "categories": "AdventureWorks Product Categories_cleaned.csv",
    "subcategories": "AdventureWorks Product Subcategories_cleaned.csv",
    "returns": "AdventureWorks Returns Data_cleaned.csv",
    "territories": "AdventureWorks Territory_cleaned.csv"
}

for table_name, filename in datasets.items():
    file_path = (PROCESSED_DIR / filename).as_posix()

    con.execute(
        f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT * FROM read_csv_auto('{file_path}')
        """
    )

    row_count = con.execute(
        f"SELECT COUNT(*) FROM {table_name}"
    ).fetchone()[0]

    print(f"Loaded table: {table_name} | Rows: {row_count}")

print("\nDATABASE TABLES:")
print(con.execute("SHOW TABLES").fetchdf())

con.close()

print("\nDUCKDB DATABASE CREATED SUCCESSFULLY!")
print("Database location:", DB_PATH)
