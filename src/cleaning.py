
import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

sales_files = [
    "AdventureWorks Sales Data 2020.csv",
    "AdventureWorks Sales Data 2021.csv",
    "AdventureWorks Sales Data 2022.csv"
]

sales_data = []
cleaning_log = []

print("=" * 60)
print("       ANTBOX - SALES DATA CLEANING PIPELINE")
print("=" * 60)

for filename in sales_files:

    file_path = RAW_DIR / filename

    df = pd.read_csv(file_path, encoding="cp1252")

    original_rows = len(df)

    
    df.columns = df.columns.str.strip()

    df["SourceFile"] = filename

    sales_data.append(df)

    cleaning_log.append({
        "Dataset": filename,
        "Original_Rows": original_rows,
        "Action": "Loaded and standardised column names",
        "Rows_Affected": 0
    })

    print(f"Loaded: {filename} | Rows: {original_rows}")


sales = pd.concat(sales_data, ignore_index=True)

print("\nTotal combined sales records:", len(sales))

date_columns = ["OrderDate", "StockDate"]

for column in date_columns:
    sales[column] = pd.to_datetime(
        sales[column], errors="coerce"
    )

    invalid_count = sales[column].isna().sum()

    cleaning_log.append({
        "Dataset": "Combined Sales",
        "Original_Rows": len(sales),
        "Action": f"Convert {column} to datetime",
        "Rows_Affected": int(invalid_count)
    })

numeric_columns = [
    "ProductKey",
    "TerritoryKey",
    "OrderLineItem",
    "OrderQuantity"
]

for column in numeric_columns:
    original_non_null = sales[column].notna().sum()

    sales[column] = pd.to_numeric(
        sales[column], errors="coerce"
    )

    invalid_count = (
        sales[column].isna().sum()
    )

    cleaning_log.append({
        "Dataset": "Combined Sales",
        "Original_Rows": len(sales),
        "Action": f"Convert {column} to numeric",
        "Rows_Affected": int(
            max(0, invalid_count -
                (len(sales) - original_non_null))
        )
    })

sales["OrderNumber"] = (
    sales["OrderNumber"].astype("string").str.strip()
)

sales["CustomerKey"] = (
    sales["CustomerKey"].astype("string").str.strip()
)
duplicate_count = int(sales.duplicated().sum())


invalid_quantity_count = int(
    (sales["OrderQuantity"].isna() |
     (sales["OrderQuantity"] <= 0)).sum()
)
output_path = PROCESSED_DIR / "sales_cleaned.csv"
sales.to_csv(output_path, index=False)

log_path = REPORT_DIR / "sales_cleaning_log.csv"

pd.DataFrame(cleaning_log).to_csv(
    log_path, index=False
)

print("\n" + "=" * 60)
print("SALES CLEANING SUMMARY")
print("=" * 60)

print("Total records:", len(sales))
print("Total columns:", len(sales.columns))
print("Duplicate rows:", duplicate_count)
print("Invalid quantities:", invalid_quantity_count)

print("\nDate ranges:")
print("First order:", sales["OrderDate"].min())
print("Last order:", sales["OrderDate"].max())

print("\nOutput saved:")
print(output_path)

print("\nCleaning log saved:")
print(log_path)

print("\nSALES CLEANING COMPLETED!")
