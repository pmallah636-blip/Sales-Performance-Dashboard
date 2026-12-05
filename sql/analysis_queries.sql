-- GLOBAL E-COMMERCE SALES PERFORMANCE DASHBOARD
-- Table name assumed: Sales
-- Queries use broadly familiar SQL. Monthly date extraction syntax can differ by database.

-- 1. Overall KPI summary
SELECT
    COUNT(DISTINCT Order_ID) AS total_orders,
    SUM(Total_Sales) AS total_sales,
    SUM(Profit) AS total_profit,
    SUM(Quantity) AS total_quantity,
    100.0 * SUM(Profit) / NULLIF(SUM(Total_Sales), 0) AS profit_margin_percent
FROM Sales;

-- 2. Region-wise sales and profit
SELECT
    Region,
    COUNT(DISTINCT Order_ID) AS total_orders,
    SUM(Total_Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM Sales
GROUP BY Region
ORDER BY total_sales DESC;

-- 3. Category-wise sales and profit
SELECT
    Product_Category,
    SUM(Total_Sales) AS total_sales,
    SUM(Profit) AS total_profit,
    SUM(Quantity) AS total_quantity
FROM Sales
GROUP BY Product_Category
ORDER BY total_sales DESC;

-- 4. Top 10 products by sales
SELECT
    Product_Name,
    SUM(Total_Sales) AS total_sales,
    SUM(Profit) AS total_profit,
    SUM(Quantity) AS total_quantity
FROM Sales
GROUP BY Product_Name
ORDER BY total_sales DESC
LIMIT 10;

-- 5. Country-wise sales
SELECT
    Country,
    SUM(Total_Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM Sales
GROUP BY Country
ORDER BY total_sales DESC;

-- 6. Customer segment analysis
SELECT
    Customer_Segment,
    COUNT(DISTINCT Order_ID) AS total_orders,
    SUM(Total_Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM Sales
GROUP BY Customer_Segment
ORDER BY total_sales DESC;

-- 7. Payment method analysis
SELECT
    Payment_Method,
    COUNT(DISTINCT Order_ID) AS total_orders,
    SUM(Total_Sales) AS total_sales
FROM Sales
GROUP BY Payment_Method
ORDER BY total_sales DESC;

-- 8. Loss-making transactions: retain and investigate, do not delete automatically
SELECT
    Order_ID, Order_Date, Product_Name, Total_Sales, Profit
FROM Sales
WHERE Profit < 0
ORDER BY Profit ASC;
