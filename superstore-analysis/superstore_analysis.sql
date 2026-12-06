-- =============================================================================
-- Superstore Analysis
-- Break Into Tech Data Analytics Certificate Course, SQL Project #1
-- Database: DB Fiddle (SQLite)
-- Author:   Sebastien Simon
--
-- Table used: superstore (item_name, category, price, stock_quantity, ...)
-- =============================================================================


-- Preview the table
SELECT *
FROM superstore
LIMIT 5;


-- 1. Every item and its price, cheapest first
SELECT
    item_name,
    price
FROM superstore
ORDER BY price;


-- 2. Average price across all items
SELECT
    AVG(price)
FROM superstore;


-- 3. Item count and average, lowest, and highest price for Kitchen Supplies
SELECT
    COUNT(*),
    AVG(price),
    MIN(price),
    MAX(price)
FROM superstore
WHERE category = 'Kitchen Supplies';


-- 4. Total air purifiers in stock
SELECT
    SUM(stock_quantity)
FROM superstore
WHERE item_name = 'Air Purifier';
