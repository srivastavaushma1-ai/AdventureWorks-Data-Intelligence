
SELECT
    COUNT(*) AS total_return_records,
    SUM(ReturnQuantity) AS total_returned_units,
    COUNT(DISTINCT ProductKey) AS products_with_returns
FROM returns;

SELECT
    p.ProductName,
    SUM(r.ReturnQuantity) AS returned_units
FROM returns r
JOIN products p
    ON r.ProductKey = p.ProductKey
GROUP BY p.ProductName
ORDER BY returned_units DESC
LIMIT 10;


SELECT
    c.CategoryName,
    SUM(r.ReturnQuantity) AS returned_units
FROM returns r
JOIN products p
    ON r.ProductKey = p.ProductKey
JOIN subcategories sc
    ON p.ProductSubcategoryKey = sc.ProductSubcategoryKey
JOIN categories c
    ON sc.ProductCategoryKey = c.ProductCategoryKey
GROUP BY c.CategoryName
ORDER BY returned_units DESC;


SELECT
    EXTRACT(YEAR FROM ReturnDate) AS return_year,
    SUM(ReturnQuantity) AS returned_units
FROM returns
GROUP BY 1
ORDER BY 1;
