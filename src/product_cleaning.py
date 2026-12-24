
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

products = pd.read_csv(
    RAW_DIR / "AdventureWorks Product Lookup.csv",
    encoding="cp1252"
)

original_rows = len(products)

products.columns = products.columns.str.strip()

for column in products.select_dtypes(include="object").columns:
    products[column] = products[column].str.strip()
    products[column] = products[column].replace("", pd.NA)

if "ProductColor" in products.columns:
    products["ProductColor"] = (
        products["ProductColor"].astype("string").str.strip().str.title()
    )
    products["ProductColor"] = products["ProductColor"].replace(
        {"": pd.NA, "Null": pd.NA, "None": pd.NA}
    )


for column in ["ProductKey", "ProductSubcategoryKey", "ProductSKU"]:
    if column in products.columns:
        products[column] = pd.to_numeric(
            products[column], errors="coerce"
        )


duplicate_count = int(products.duplicated().sum())

if duplicate_count > 0:
    products.loc[products.duplicated(keep="first")].to_csv(
        REPORT_DIR / "product_duplicate_records.csv",
        index=False
    )

products = products.drop_duplicates().copy()

if "ProductColor" in products.columns:
    products["ProductColor_Status"] = products["ProductColor"].apply(
        lambda value: "Missing" if pd.isna(value) else "Available"
    )

output_path = PROCESSED_DIR / "product_cleaned.csv"
products.to_csv(output_path, index=False)

log = [
    {"Metric": "Original rows", "Value": original_rows},
    {"Metric": "Duplicate rows removed", "Value": duplicate_count},
    {"Metric": "Final rows", "Value": len(products)},
    {
        "Metric": "Missing product colours",
        "Value": int(products["ProductColor"].isna().sum())
        if "ProductColor" in products.columns else 0
    }
]

pd.DataFrame(log).to_csv(
    REPORT_DIR / "product_cleaning_log.csv",
    index=False
)

print("PRODUCT CLEANING COMPLETED!")
print("Original rows:", original_rows)
print("Duplicate rows removed:", duplicate_count)
print("Final rows:", len(products))

if "ProductColor" in products.columns:
    print("Missing product colours:", products["ProductColor"].isna().sum())

print("Cleaned file saved:", output_path)
print("Cleaning log saved:", REPORT_DIR / "product_cleaning_log.csv")
