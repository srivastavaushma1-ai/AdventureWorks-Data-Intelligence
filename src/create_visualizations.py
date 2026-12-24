import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

monthly = pd.read_csv(REPORTS_DIR / "monthly_sales.csv")
monthly["period"] = (
    monthly["sales_year"].astype(int).astype(str)
    + "-"
    + monthly["sales_month"].astype(int).astype(str).str.zfill(2)
)

plt.figure(figsize=(12, 5))
plt.plot(monthly["period"], monthly["units_sold"], marker="o")
plt.title("Monthly Units Sold")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig(REPORTS_DIR / "monthly_sales_trend.png", dpi=300)
plt.close()


products = pd.read_csv(REPORTS_DIR / "top_products.csv")

plt.figure(figsize=(10, 6))
plt.barh(products["ProductName"][::-1], products["units_sold"][::-1])
plt.title("Top 10 Products by Units Sold")
plt.xlabel("Units Sold")
plt.tight_layout()
plt.savefig(REPORTS_DIR / "top_products.png", dpi=300)
plt.close()

returns = pd.read_csv(REPORTS_DIR / "category_return_rates.csv")

plt.figure(figsize=(8, 5))
plt.bar(
    returns["CategoryName"],
    returns["return_rate_percentage"]
)
plt.title("Return Rate by Product Category")
plt.xlabel("Category")
plt.ylabel("Return Rate (%)")
plt.tight_layout()
plt.savefig(REPORTS_DIR / "category_return_rates.png", dpi=300)
plt.close()

print("All 3 visualizations created successfully!")