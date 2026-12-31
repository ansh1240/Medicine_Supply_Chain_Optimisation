 
-- ============================================
-- MEDICINE SUPPLY CHAIN OPTIMISATION
-- DATABASE SCHEMA
-- ============================================

-- 1. Create Database

CREATE DATABASE IF NOT EXISTS medicine_supply_chain;

USE medicine_supply_chain;


-- 2. Create Pharmacy Sales Table

CREATE TABLE IF NOT EXISTS pharmacy_sales (

    id BIGINT AUTO_INCREMENT PRIMARY KEY,

    Transaction_ID VARCHAR(50),
    Medicine_ID VARCHAR(50),
    Medicine_Name VARCHAR(150),
    Category VARCHAR(100),

    Supplier_ID VARCHAR(50),
    Supplier_Name VARCHAR(150),

    Purchase_Price DECIMAL(12,2),
    Selling_Price DECIMAL(12,2),

    Quantity_Sold INT,
    Stock_Quantity INT,
    Purchase_Quantity INT,

    Expiry_Date DATE,
    Sale_Date DATE,

    Revenue DECIMAL(14,2),
    Profit DECIMAL(14,2),

    INDEX idx_medicine (Medicine_ID),
    INDEX idx_sale_date (Sale_Date),
    INDEX idx_supplier (Supplier_ID)

);

-- 3. Verify Database and Table

SHOW TABLES;

DESCRIBE pharmacy_sales;
