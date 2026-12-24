
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORTS_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

file_path = RAW_DIR / "AdventureWorks Returns Data.csv"

df = pd.read_csv(file_path, encoding="cp1252")

initial_rows = len(df)

df["ReturnDate"] = pd.to_datetime(df["ReturnDate"], errors="coerce")


duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates()

invalid_dates = int(df["ReturnDate"].isna().sum())
invalid_quantities = int((df["ReturnQuantity"] <= 0).sum())


df = df.dropna(subset=["ReturnDate"])
df = df[df["ReturnQuantity"] > 0]

# Save cleaned dataset
output_path = PROCESSED_DIR / "AdventureWorks Returns Data_cleaned.csv"
df.to_csv(output_path, index=False)


log = pd.DataFrame([{
    "Initial_Rows": initial_rows,
    "Final_Rows": len(df),
    "Duplicates_Removed": duplicates_removed,
    "Invalid_Dates": invalid_dates,
    "Invalid_Quantities": invalid_quantities
}])

log.to_csv(REPORTS_DIR / "returns_cleaning_log.csv", index=False)

print("Returns cleaning completed!")
print("Initial rows:", initial_rows)
print("Final rows:", len(df))
print("Duplicates removed:", duplicates_removed)
print("Invalid dates:", invalid_dates)
print("Invalid quantities:", invalid_quantities)
print("Saved to:", output_path)
