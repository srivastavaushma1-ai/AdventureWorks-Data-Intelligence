
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

file_path = RAW_DIR / "AdventureWorks Customer Lookup.csv"
customers = pd.read_csv(file_path, encoding="cp1252")

original_rows = len(customers)
cleaning_log = []

customers.columns = customers.columns.str.strip()

for column in customers.select_dtypes(include="object").columns:
    customers[column] = customers[column].str.strip()
    customers[column] = customers[column].replace("", pd.NA)

duplicate_mask = customers.duplicated(keep="first")
duplicate_count = int(duplicate_mask.sum())

if duplicate_count > 0:
    customers.loc[duplicate_mask].to_csv(
        REPORT_DIR / "customer_duplicate_records.csv",
        index=False
    )

customers = customers.drop_duplicates().copy()

customers["CustomerKey"] = customers["CustomerKey"].astype("string").str.strip()

customers["CustomerKey_Status"] = "Valid"

missing_key = customers["CustomerKey"].isna() | (
    customers["CustomerKey"] == ""
)
placeholder_key = customers["CustomerKey"].str.contains(
    "---", na=False
)

customers.loc[missing_key, "CustomerKey_Status"] = "Missing"
customers.loc[placeholder_key, "CustomerKey_Status"] = "Placeholder"
if "EmailAddress" in customers.columns:
    customers["EmailAddress"] = (
        customers["EmailAddress"].astype("string").str.strip().str.lower()
    )

if "BirthDate" in customers.columns:
    customers["BirthDate"] = pd.to_datetime(
        customers["BirthDate"], errors="coerce"
    )

for column in ["AnnualIncome", "TotalChildren"]:
    if column in customers.columns:
        customers[column] = pd.to_numeric(
            customers[column], errors="coerce"
        )

output_path = PROCESSED_DIR / "customer_cleaned.csv"
customers.to_csv(output_path, index=False)

cleaning_log = [
    {"Metric": "Original rows", "Value": original_rows},
    {"Metric": "Exact duplicate rows removed", "Value": duplicate_count},
    {"Metric": "Final rows", "Value": len(customers)},
    {"Metric": "Missing CustomerKey", "Value": int(missing_key.sum())},
    {"Metric": "Placeholder CustomerKey", "Value": int(placeholder_key.sum())},
    {"Metric": "Missing email addresses", "Value": int(customers["EmailAddress"].isna().sum())},
]

log_df = pd.DataFrame(cleaning_log)
log_df.to_csv(REPORT_DIR / "customer_cleaning_log.csv", index=False)

print("CUSTOMER CLEANING COMPLETED!")
print("Original rows:", original_rows)
print("Duplicate rows removed:", duplicate_count)
print("Final rows:", len(customers))
print("Missing customer IDs:", int(missing_key.sum()))
print("Placeholder customer IDs:", int(placeholder_key.sum()))
print("Cleaned file saved:", output_path)
print("Cleaning log saved:", REPORT_DIR / "customer_cleaning_log.csv")
