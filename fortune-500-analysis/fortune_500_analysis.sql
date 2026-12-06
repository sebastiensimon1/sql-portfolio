-- =============================================================================
-- Fortune 500 Workplace Analysis
-- Break Into Tech Data Analytics Certificate Course, SQL Project #2
-- Database: DB Fiddle (SQLite)
-- Author:   Sebastien Simon
--
-- Tables used: fortune_companies (43 rows)
-- =============================================================================


-- 1. Technology or Healthcare companies with healthcare benefits and 20+ PTO days
SELECT company_name, industry, paid_time_off_days
FROM fortune_companies
WHERE industry IN ('Technology', 'Healthcare')
  AND healthcare_benefits = 1
  AND paid_time_off_days >= 20;


-- 2. Top five companies by revenue per employee
SELECT company_name, ROUND(revenue / employees, 6) AS revenue_per_employee
FROM fortune_companies
ORDER BY revenue_per_employee DESC
LIMIT 5;


-- 3. Categorize companies by paid time off
SELECT company_name,
       paid_time_off_days,
       CASE
         WHEN paid_time_off_days >= 22 THEN 'Excellent PTO'
         WHEN paid_time_off_days >= 17 THEN 'Good PTO'
         ELSE 'Limited PTO'
       END AS pto_category
FROM fortune_companies
ORDER BY paid_time_off_days DESC;


-- 4. Industries with average employee tenure above 6 years
SELECT industry,
       ROUND(AVG(avg_employee_tenure), 2) AS avg_tenure,
       COUNT(*) AS num_companies
FROM fortune_companies
GROUP BY industry
HAVING AVG(avg_employee_tenure) > 6;


-- 5. Company count and total revenue by industry, excluding Retail
SELECT industry,
       COUNT(*) AS num_companies,
       ROUND(SUM(revenue), 2) AS total_revenue
FROM fortune_companies
WHERE industry NOT IN ('Retail')
GROUP BY industry
ORDER BY total_revenue DESC;
