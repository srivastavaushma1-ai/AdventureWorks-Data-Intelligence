
SELECT
    COUNT(DISTINCT OrderNumber) AS total_orders,
    SUM(OrderQuantity) AS total_units_sold,
    COUNT(DISTINCT CustomerKey) AS unique_customers,
    COUNT(DISTINCT ProductKey) AS products_sold
FROM sales;


SELECT
    EXTRACT(YEAR FROM OrderDate) AS sales_year,
    EXTRACT(MONTH FROM OrderDate) AS sales_month,
    SUM(OrderQuantity) AS units_sold,
    COUNT(DISTINCT OrderNumber) AS total_orders
FROM sales
GROUP BY 1, 2
ORDER BY 1, 2;

SELECT
    p.ProductName,
    SUM(s.OrderQuantity) AS units_sold
FROM sales s
JOIN products p
    ON s.ProductKey = p.ProductKey
GROUP BY p.ProductName
ORDER BY units_sold DESC
LIMIT 10;

SELECT
    t.Region,
    t.Country,
    SUM(s.OrderQuantity) AS units_sold,
    COUNT(DISTINCT s.OrderNumber) AS total_orders
FROM sales s
JOIN territories t
    ON s.TerritoryKey = t.SalesTerritoryKey
GROUP BY t.Region, t.Country
ORDER BY units_sold DESC;

SELECT
    c.CategoryName,
    SUM(s.OrderQuantity) AS units_sold,
    COUNT(DISTINCT s.OrderNumber) AS total_orders
FROM sales s
JOIN products p
    ON s.ProductKey = p.ProductKey
JOIN subcategories sc
    ON p.ProductSubcategoryKey = sc.ProductSubcategoryKey
JOIN categories c
    ON sc.ProductCategoryKey = c.ProductCategoryKey
GROUP BY c.CategoryName
ORDER BY units_sold DESC;


SELECT
    SourceFile,
    COUNT(*) AS sales_records,
    SUM(OrderQuantity) AS total_quantity,
    AVG(OrderQuantity) AS average_quantity
FROM sales
GROUP BY SourceFile
ORDER BY SourceFile;



SELECT
    EXTRACT(YEAR FROM OrderDate) AS sales_year,
    EXTRACT(MONTH FROM OrderDate) AS sales_month,
    COUNT(*) AS sales_records,
    SUM(OrderQuantity) AS units_sold,
    ROUND(AVG(OrderQuantity), 2) AS avg_quantity_per_record
FROM sales
GROUP BY 1, 2
ORDER BY 1, 2;

SELECT
    EXTRACT(YEAR FROM s.OrderDate) AS sales_year,
    t.Region,
    t.Country,
    SUM(s.OrderQuantity) AS units_sold
FROM sales s
JOIN territories t
    ON s.TerritoryKey = t.SalesTerritoryKey
GROUP BY 1, 2, 3
ORDER BY 1, units_sold DESC;


SELECT
    COUNT(*) AS total_sales_records,
    COUNT(p.ProductKey) AS matched_products,
    COUNT(t.SalesTerritoryKey) AS matched_territories,
    COUNT(*) - COUNT(p.ProductKey) AS unmatched_products,
    COUNT(*) - COUNT(t.SalesTerritoryKey) AS unmatched_territories
FROM sales s
LEFT JOIN products p
    ON s.ProductKey = p.ProductKey
LEFT JOIN territories t
    ON s.TerritoryKey = t.SalesTerritoryKey;


-- 10. Overall revenue and profit
SELECT
    SUM(s.OrderQuantity * p.ProductPrice) AS total_revenue,
    SUM(s.OrderQuantity * p.ProductCost) AS total_cost,
    SUM(s.OrderQuantity * (p.ProductPrice - p.ProductCost)) AS total_profit,
    ROUND(
        100.0 * SUM(s.OrderQuantity * (p.ProductPrice - p.ProductCost))
        / NULLIF(SUM(s.OrderQuantity * p.ProductPrice), 0),
        2
    ) AS profit_margin_percentage
FROM sales s
JOIN products p
    ON s.ProductKey = p.ProductKey;


-- 11. Revenue and profit by product category
SELECT
    c.CategoryName,
    ROUND(SUM(s.OrderQuantity * p.ProductPrice), 2) AS revenue,
    ROUND(SUM(s.OrderQuantity * (p.ProductPrice - p.ProductCost)), 2) AS profit
FROM sales s
JOIN products p
    ON s.ProductKey = p.ProductKey
JOIN subcategories sc
    ON p.ProductSubcategoryKey = sc.ProductSubcategoryKey
JOIN categories c
    ON sc.ProductCategoryKey = c.ProductCategoryKey
GROUP BY c.CategoryName
ORDER BY revenue DESC;



SELECT
    p.ProductName,
    ROUND(SUM(s.OrderQuantity * p.ProductPrice), 2) AS revenue,
    ROUND(SUM(s.OrderQuantity * (p.ProductPrice - p.ProductCost)), 2) AS profit
FROM sales s
JOIN products p
    ON s.ProductKey = p.ProductKey
GROUP BY p.ProductName
ORDER BY revenue DESC
LIMIT 10;

-- 1. Overall returns summary
SELECT
    COUNT(*) AS total_return_records,
    SUM(ReturnQuantity) AS total_units_returned,
    COUNT(DISTINCT ProductKey) AS products_with_returns
FROM returns;


-- 2. Most returned products
SELECT
    p.ProductName,
    SUM(r.ReturnQuantity) AS total_units_returned
FROM returns r
JOIN products p
    ON r.ProductKey = p.ProductKey
GROUP BY p.ProductName
ORDER BY total_units_returned DESC
LIMIT 10;


-- 3. Returns by product category
SELECT
    c.CategoryName,
    SUM(r.ReturnQuantity) AS total_units_returned
FROM returns r
JOIN products p
    ON r.ProductKey = p.ProductKey
JOIN subcategories s
    ON p.ProductSubcategoryKey = s.ProductSubcategoryKey
JOIN categories c
    ON s.ProductCategoryKey = c.ProductCategoryKey
GROUP BY c.CategoryName
ORDER BY total_units_returned DESC;


SELECT
    t.Region,
    t.Country,
    SUM(r.ReturnQuantity) AS total_units_returned
FROM returns r
JOIN territories t
    ON r.TerritoryKey = t.SalesTerritoryKey
GROUP BY t.Region, t.Country
ORDER BY total_units_returned DESC;



SELECT
    EXTRACT(YEAR FROM ReturnDate) AS return_year,
    SUM(ReturnQuantity) AS total_units_returned
FROM returns
GROUP BY return_year
ORDER BY return_year;

WITH sales_total AS (
    SELECT SUM(OrderQuantity) AS sold_units
    FROM sales
),
returns_total AS (
    SELECT SUM(ReturnQuantity) AS returned_units
    FROM returns
)
SELECT
    returned_units,
    sold_units,
    ROUND(100.0 * returned_units / NULLIF(sold_units, 0), 2)
        AS return_rate_percentage
FROM returns_total, sales_total;

WITH sales_by_category AS (
    SELECT c.CategoryName, SUM(s.OrderQuantity) AS sold_units
    FROM sales s
    JOIN products p ON s.ProductKey = p.ProductKey
    JOIN subcategories sc
        ON p.ProductSubcategoryKey = sc.ProductSubcategoryKey
    JOIN categories c
        ON sc.ProductCategoryKey = c.ProductCategoryKey
    GROUP BY c.CategoryName
),
returns_by_category AS (
    SELECT c.CategoryName, SUM(r.ReturnQuantity) AS returned_units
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
    ROUND(100.0 * r.returned_units / NULLIF(s.sold_units, 0), 2)
        AS return_rate_percentage
FROM sales_by_category s
JOIN returns_by_category r USING (CategoryName)
ORDER BY return_rate_percentage DESC;



WITH sales_by_product AS (
    SELECT ProductKey, SUM(OrderQuantity) AS sold_units
    FROM sales
    GROUP BY ProductKey
),
returns_by_product AS (
    SELECT ProductKey, SUM(ReturnQuantity) AS returned_units
    FROM returns
    GROUP BY ProductKey
)
SELECT
    p.ProductName,
    s.sold_units,
    r.returned_units,
    ROUND(100.0 * r.returned_units / NULLIF(s.sold_units, 0), 2)
        AS return_rate_percentage
FROM sales_by_product s
JOIN returns_by_product r USING (ProductKey)
JOIN products p ON p.ProductKey = s.ProductKey
WHERE s.sold_units >= 100
ORDER BY return_rate_percentage DESC
LIMIT 10;

SELECT
    MIN(ReturnDate) AS first_return_date,
    MAX(ReturnDate) AS last_return_date,
    COUNT(*) AS return_records,
    SUM(ReturnQuantity) AS returned_units
FROM returns;