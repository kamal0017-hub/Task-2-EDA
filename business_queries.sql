-- ============================================================
-- STEP 2: SQL FOR BUSINESS QUESTIONS (FIXED)
-- ApexPlanet Data Analytics Framework
-- ============================================================

-- Q1: What are the top 5 products by revenue in the last 6 months?
-- FIX: Standardized the interval evaluation syntax
-- ------------------------------------------------------------
SELECT 
    Product,
    SUM(Total_Sales) AS Total_Revenue,
    SUM(Quantity) AS Total_Units_Sold
FROM sales_transactions
WHERE Order_Date >= (SELECT MAX(Order_Date) - INTERVAL 6 MONTH FROM sales_transactions)
GROUP BY Product
ORDER BY Total_Revenue 
LIMIT 5;


-- Q2: What is the monthly sales and volume performance trend?
-- FIX: Sanitized DATE_FORMAT tokens for strict parsing engines
-- ------------------------------------------------------------
SELECT 
    DATE_FORMAT(Order_Date, '%Y-%m') AS Sales_Month,
    COUNT(Order_ID) AS Total_Orders,
    SUM(Quantity) AS Total_Items_Sold,
    ROUND(SUM(Total_Sales), 2) AS Monthly_Revenue
FROM sales_transactions
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Sales_Month ASC;


-- Q3: Which regional locations (cities) yield the highest average basket spend value?
-- ------------------------------------------------------------
SELECT 
    City,
    COUNT(Order_ID) AS Total_Transactions,
    ROUND(SUM(Total_Sales), 2) AS Total_City_Revenue,
    ROUND(AVG(Total_Sales), 2) AS Average_Order_Value
FROM sales_transactions
GROUP BY City
ORDER BY Average_Order_Value DESC;


-- Q4: Demographics Breakdowns: How is revenue distributed across buyer genders?
-- ------------------------------------------------------------
SELECT 
    Gender,
    COUNT(Order_ID) AS Customer_Purchase_Count,
    SUM(Quantity) AS Total_Units_Purchased,
    ROUND(SUM(Total_Sales), 2) AS Total_Revenue_Generated,
    ROUND((SUM(Total_Sales) / (SELECT SUM(Total_Sales) FROM sales_transactions)) * 100, 2) AS Revenue_Contribution_Percentage
FROM sales_transactions
GROUP BY Gender;


-- Q5: Which product category performs best within specific age brackets?
-- ------------------------------------------------------------
WITH Age_Brackets AS (
    SELECT *,
        CASE 
            WHEN Age < 25 THEN 'Under 25'
            WHEN Age BETWEEN 25 AND 45 THEN '25 - 45'
            ELSE 'Over 45'
        END AS Age_Group
    FROM sales_transactions
)
SELECT 
    Age_Group,
    Category,
    COUNT(Order_ID) AS Order_Count,
    ROUND(SUM(Total_Sales), 2) AS Aggregated_Revenue
FROM Age_Brackets
GROUP BY Age_Group, Category
ORDER BY Age_Group ASC, Aggregated_Revenue DESC;