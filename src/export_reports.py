
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "adventureworks.duckdb"
REPORTS_DIR = BASE_DIR / "reports"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

queries = {
    "business_summary": """
        SELECT
            COUNT(DISTINCT OrderNumber) AS total_orders,
            SUM(OrderQuantity) AS total_units_sold,
            COUNT(DISTINCT CustomerKey) AS unique_customer_keys,
            COUNT(DISTINCT ProductKey) AS products_sold
        FROM sales
    """,

    "monthly_sales": """
        SELECT
            EXTRACT(YEAR FROM OrderDate) AS sales_year,
            EXTRACT(MONTH FROM OrderDate) AS sales_month,
            SUM(OrderQuantity) AS units_sold,
            COUNT(DISTINCT OrderNumber) AS total_orders
        FROM sales
        GROUP BY 1, 2
        ORDER BY 1, 2
    """,

    "top_products": """
        SELECT
            p.ProductName,
            SUM(s.OrderQuantity) AS units_sold
        FROM sales s
        JOIN products p ON s.ProductKey = p.ProductKey
        GROUP BY p.ProductName
        ORDER BY units_sold DESC
        LIMIT 10
    """,

    "territory_performance": """
        SELECT
            t.Region,
            t.Country,
            SUM(s.OrderQuantity) AS units_sold,
            COUNT(DISTINCT s.OrderNumber) AS total_orders
        FROM sales s
        JOIN territories t
            ON s.TerritoryKey = t.SalesTerritoryKey
        GROUP BY t.Region, t.Country
        ORDER BY units_sold DESC
    """,

    "category_return_rates": """
        WITH sales_data AS (
            SELECT c.CategoryName, SUM(s.OrderQuantity) AS sold_units
            FROM sales s
            JOIN products p ON s.ProductKey = p.ProductKey
            JOIN subcategories sc
                ON p.ProductSubcategoryKey = sc.ProductSubcategoryKey
            JOIN categories c
                ON sc.ProductCategoryKey = c.ProductCategoryKey
            GROUP BY c.CategoryName
        ),
        return_data AS (
            SELECT c.CategoryName,
                   SUM(r.ReturnQuantity) AS returned_units
            FROM returns r
            JOIN products p ON r.ProductKey = p.ProductKey
            JOIN subcategories sc
                ON p.ProductSubcategoryKey = sc.ProductSubcategoryKey
            JOIN categories c
                ON sc.ProductCategoryKey = c.ProductCategoryKey
            GROUP BY c.CategoryName
        )
        SELECT
            s.CategoryName,
            s.sold_units,
            r.returned_units,
            ROUND(
                100.0 * r.returned_units / NULLIF(s.sold_units, 0), 2
            ) AS return_rate_percentage
        FROM sales_data s
        JOIN return_data r USING (CategoryName)
        ORDER BY return_rate_percentage DESC
    """,

    "product_return_rates": """
        WITH sales_data AS (
            SELECT ProductKey, SUM(OrderQuantity) AS sold_units
            FROM sales
            GROUP BY ProductKey
        ),
        return_data AS (
            SELECT ProductKey, SUM(ReturnQuantity) AS returned_units
            FROM returns
            GROUP BY ProductKey
        )
        SELECT
            p.ProductName,
            s.sold_units,
            r.returned_units,
            ROUND(
                100.0 * r.returned_units / NULLIF(s.sold_units, 0), 2
            ) AS return_rate_percentage
        FROM sales_data s
        JOIN return_data r USING (ProductKey)
        JOIN products p ON p.ProductKey = s.ProductKey
        WHERE s.sold_units >= 100
        ORDER BY return_rate_percentage DESC
        LIMIT 10
    """
}

con = duckdb.connect(str(DB_PATH), read_only=True)

for report_name, query in queries.items():
    df = con.execute(query).fetchdf()

    output_path = REPORTS_DIR / f"{report_name}.csv"
    df.to_csv(output_path, index=False)

    print(f"Exported: {report_name}.csv | Rows: {len(df)}")

con.close()

print("\nAll reports exported successfully!")
