
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

lookup_files = [
    "AdventureWorks Calendar Lookup.csv",
    "AdventureWorks Product Categories Lookup.csv",
    "AdventureWorks Product Subcategories Lookup.csv",
    "AdventureWorks Territory Lookup.csv"
]

summary = []

for filename in lookup_files:
    file_path = RAW_DIR / filename
    df = pd.read_csv(file_path, encoding="cp1252")

    original_rows = len(df)
    df.columns = df.columns.str.strip()

   
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()
        df[column] = df[column].replace("", pd.NA)


    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    output_name = filename.replace(" Lookup", "").replace(".csv", "_cleaned.csv")
    output_path = PROCESSED_DIR / output_name

    df.to_csv(output_path, index=False)

    summary.append({
        "Dataset": filename,
        "Original_Rows": original_rows,
        "Duplicates_Removed": duplicate_count,
        "Final_Rows": len(df),
        "Missing_Cells": int(df.isna().sum().sum())
    })

    print(f"Processed: {filename}")
    print(f"Rows: {original_rows} -> {len(df)}")

summary_df = pd.DataFrame(summary)
summary_df.to_csv(REPORT_DIR / "lookup_cleaning_summary.csv", index=False)

print("\nLOOKUP CLEANING COMPLETED!")
print(summary_df.to_string(index=False))
