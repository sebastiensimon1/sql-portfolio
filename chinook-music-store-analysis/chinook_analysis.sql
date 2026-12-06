-- =============================================================================
-- Chinook Music Store Analysis
-- Break Into Tech Data Analytics Certificate Course, Final SQL Project
-- Database: Chinook (SQLite), 11 tables
-- Author:   Sebastien Simon
--
-- Questions 1 to 14 are the assigned questions.
-- Questions 15 to 17 are extra questions added to round out the analysis.
-- =============================================================================


-- 1. Customers outside the US
SELECT
    FirstName || ' ' || LastName AS full_name,
    CustomerId,
    Country
FROM customers
WHERE Country <> 'USA';


-- 2. Customers from Brazil
SELECT
    FirstName || ' ' || LastName AS full_name,
    CustomerId,
    Country
FROM customers
WHERE Country = 'Brazil';


-- 3. Invoices for customers in Brazil
SELECT
    c.FirstName || ' ' || c.LastName AS full_name,
    i.InvoiceId,
    i.InvoiceDate,
    i.BillingCountry
FROM customers c
INNER JOIN invoices i
    ON c.CustomerId = i.CustomerId
WHERE c.Country = 'Brazil';


-- 4. Employees who are Sales Support Agents
SELECT *
FROM employees
WHERE Title = 'Sales Support Agent';


-- 5. Distinct billing countries
SELECT DISTINCT
    BillingCountry
FROM invoices;


-- 6. Invoices handled by each sales agent
SELECT
    e.FirstName || ' ' || e.LastName AS sales_agent,
    i.InvoiceId,
    i.Total
FROM employees e
INNER JOIN customers c
    ON c.SupportRepId = e.EmployeeId
INNER JOIN invoices i
    ON i.CustomerId = c.CustomerId
WHERE e.Title = 'Sales Support Agent';


-- 7. Invoice total, customer, country, and sales agent for every invoice
SELECT
    i.Total,
    c.FirstName || ' ' || c.LastName AS customer_name,
    c.Country,
    e.FirstName || ' ' || e.LastName AS sales_agent
FROM invoices i
INNER JOIN customers c
    ON i.CustomerId = c.CustomerId
INNER JOIN employees e
    ON c.SupportRepId = e.EmployeeId;


-- 8. Number of invoices in 2009
SELECT
    COUNT(*) AS invoices_2009
FROM invoices
WHERE InvoiceDate LIKE '2009%';


-- 9. Total sales in 2009
SELECT
    ROUND(SUM(Total), 2) AS total_sales_2009
FROM invoices
WHERE InvoiceDate LIKE '2009%';


-- 10. Track name for each invoice line
SELECT
    ii.InvoiceLineId,
    t.Name AS track_name
FROM invoice_items ii
INNER JOIN tracks t
    ON ii.TrackId = t.TrackId;


-- 11. Track name and artist for each invoice line
SELECT
    ii.InvoiceLineId,
    t.Name AS track_name,
    ar.Name AS artist_name
FROM invoice_items ii
INNER JOIN tracks t
    ON ii.TrackId = t.TrackId
INNER JOIN albums al
    ON t.AlbumId = al.AlbumId
INNER JOIN artists ar
    ON al.ArtistId = ar.ArtistId;


-- 12. Every track with its album, media type, and genre
SELECT
    t.TrackId,
    t.Name AS track_name,
    al.Title AS album_name,
    mt.Name AS media_type,
    g.Name AS genre
FROM tracks t
LEFT JOIN albums al
    ON t.AlbumId = al.AlbumId
LEFT JOIN media_types mt
    ON t.MediaTypeId = mt.MediaTypeId
LEFT JOIN genres g
    ON t.GenreId = g.GenreId;


-- 13. Total sales by sales agent
SELECT
    e.FirstName || ' ' || e.LastName AS sales_agent,
    ROUND(SUM(i.Total), 2) AS total_sales
FROM employees e
INNER JOIN customers c
    ON c.SupportRepId = e.EmployeeId
INNER JOIN invoices i
    ON i.CustomerId = c.CustomerId
GROUP BY e.EmployeeId;


-- 14. Top sales agent in 2009
SELECT
    e.FirstName || ' ' || e.LastName AS sales_agent,
    ROUND(SUM(i.Total), 2) AS total_sales_2009
FROM employees e
INNER JOIN customers c
    ON c.SupportRepId = e.EmployeeId
INNER JOIN invoices i
    ON i.CustomerId = c.CustomerId
WHERE i.InvoiceDate LIKE '2009%'
GROUP BY e.EmployeeId
ORDER BY total_sales_2009 DESC
LIMIT 1;


-- 15. Extra: top 3 genres by tracks sold
SELECT
    g.Name AS genre,
    COUNT(*) AS tracks_sold
FROM invoice_items ii
JOIN tracks t
    ON ii.TrackId = t.TrackId
JOIN genres g
    ON t.GenreId = g.GenreId
GROUP BY g.Name
ORDER BY tracks_sold DESC
LIMIT 3;


-- 16. Extra: top 3 countries by revenue
SELECT
    c.Country,
    ROUND(SUM(i.Total), 2) AS revenue
FROM invoices i
JOIN customers c
    ON i.CustomerId = c.CustomerId
GROUP BY c.Country
ORDER BY revenue DESC
LIMIT 3;


-- 17. Extra: top 3 artists by revenue
SELECT
    ar.Name AS artist,
    ROUND(SUM(ii.UnitPrice * ii.Quantity), 2) AS revenue
FROM invoice_items ii
JOIN tracks t
    ON ii.TrackId = t.TrackId
JOIN albums al
    ON t.AlbumId = al.AlbumId
JOIN artists ar
    ON al.ArtistId = ar.ArtistId
GROUP BY ar.ArtistId
ORDER BY revenue DESC
LIMIT 3;
