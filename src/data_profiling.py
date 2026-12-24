
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Find all CSV files
csv_files = list(RAW_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in data/raw!")

summary = []
column_report = []

print("=" * 65)
print("       ANTBOX - DATA PROFILING & QUALITY AUDIT")
print("=" * 65)

for file in csv_files:

    df = pd.read_csv(file, encoding="cp1252")
    rows, cols = df.shape

    duplicate_rows = df.duplicated().sum()
    missing_cells = df.isnull().sum().sum()

    print(f"\nDataset: {file.name}")
    print("-" * 50)
    print(f"Rows: {rows}")
    print(f"Columns: {cols}")
    print(f"Duplicate rows: {duplicate_rows}")
    print(f"Missing cells: {missing_cells}")

    summary.append({
        "Dataset": file.name,
        "Rows": rows,
        "Columns": cols,
        "Duplicate_Rows": duplicate_rows,
        "Missing_Cells": missing_cells
    })

    for column in df.columns:

        column_report.append({
            "Dataset": file.name,
            "Column": column,
            "Data_Type": str(df[column].dtype),
            "Missing_Values": df[column].isnull().sum(),
            "Unique_Values": df[column].nunique(),
            "Duplicate_Values": df[column].duplicated().sum()
        })

        if df[column].isnull().sum() > 0:
            print(
                f"  Missing in {column}: "
                f"{df[column].isnull().sum()}"
            )


summary_df = pd.DataFrame(summary)
columns_df = pd.DataFrame(column_report)

summary_df.to_csv(
    REPORT_DIR / "dataset_summary.csv", index=False
)

columns_df.to_csv(
    REPORT_DIR / "column_quality_report.csv", index=False
)

print("\n" + "=" * 65)
print("DATA PROFILING COMPLETED SUCCESSFULLY")
print("=" * 65)

print("\nSummary:")
print(summary_df.to_string(index=False))

print("\nReports saved inside the reports folder.")
