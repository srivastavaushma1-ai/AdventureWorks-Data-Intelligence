import duckdb
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "adventureworks.duckdb"
REPORTS_DIR = BASE_DIR / "reports"


def test_database_exists():
    assert DB_PATH.exists()


def test_sales_table():
    con = duckdb.connect(str(DB_PATH), read_only=True)
    count = con.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
    con.close()
    assert count == 56046


def test_customer_table():
    con = duckdb.connect(str(DB_PATH), read_only=True)
    count = con.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
    con.close()
    assert count == 18152


def test_sales_have_valid_quantities():
    con = duckdb.connect(str(DB_PATH), read_only=True)
    invalid = con.execute(
        "SELECT COUNT(*) FROM sales WHERE OrderQuantity <= 0"
    ).fetchone()[0]
    con.close()
    assert invalid == 0


def test_exported_reports_exist():
    expected_files = [
        "business_summary.csv",
        "monthly_sales.csv",
        "top_products.csv",
        "territory_performance.csv",
        "category_return_rates.csv",
        "product_return_rates.csv",
    ]

    for filename in expected_files:
        assert (REPORTS_DIR / filename).exists()


def test_monthly_sales_report():
    df = pd.read_csv(REPORTS_DIR / "monthly_sales.csv")
    assert len(df) == 30
    assert df["units_sold"].notna().all()