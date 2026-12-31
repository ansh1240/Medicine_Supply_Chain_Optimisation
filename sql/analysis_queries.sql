USE medicine_supply_chain;

SELECT
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    SUM(Quantity_Sold) AS Total_Units_Sold
FROM pharmacy_sales;

SELECT
    Medicine_ID,
    Medicine_Name,
    SUM(Quantity_Sold) AS Total_Quantity_Sold
FROM pharmacy_sales
GROUP BY Medicine_ID, Medicine_Name
ORDER BY Total_Quantity_Sold DESC
LIMIT 10;

SELECT
    Medicine_ID,
    Medicine_Name,
    MAX(Stock_Quantity) AS Available_Stock
FROM pharmacy_sales
GROUP BY Medicine_ID, Medicine_Name
ORDER BY Available_Stock ASC;

SELECT
    Medicine_ID,
    Medicine_Name,
    MAX(Stock_Quantity) AS Available_Stock
FROM pharmacy_sales
GROUP BY Medicine_ID, Medicine_Name
HAVING MAX(Stock_Quantity) <= 10
ORDER BY Available_Stock ASC;

SELECT
    Supplier_ID,
    Supplier_Name,
    COUNT(DISTINCT Medicine_ID) AS Medicines_Supplied,
    SUM(Purchase_Quantity) AS Total_Purchased
FROM pharmacy_sales
GROUP BY Supplier_ID, Supplier_Name
ORDER BY Total_Purchased DESC;

SELECT
    DATE_FORMAT(Sale_Date, '%Y-%m') AS Sales_Month,
    SUM(Quantity_Sold) AS Total_Units_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM pharmacy_sales
GROUP BY DATE_FORMAT(Sale_Date, '%Y-%m')
ORDER BY Sales_Month;

SELECT
    Medicine_ID,
    Medicine_Name,
    DATE_FORMAT(Sale_Date, '%Y-%m') AS Sales_Month,
    SUM(Quantity_Sold) AS Monthly_Demand
FROM pharmacy_sales
GROUP BY
    Medicine_ID,
    Medicine_Name,
    DATE_FORMAT(Sale_Date, '%Y-%m')
ORDER BY Medicine_ID, Sales_Month;

SELECT
    Medicine_ID,
    Medicine_Name,
    MAX(Stock_Quantity) AS Available_Stock
FROM pharmacy_sales
GROUP BY Medicine_ID, Medicine_Name
HAVING MAX(Stock_Quantity) = 0;