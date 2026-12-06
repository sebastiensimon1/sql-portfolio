# 🏢 Fortune 500 Workplace Analysis

![SQL](https://img.shields.io/badge/SQL-1F3A5F?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![Project 2](https://img.shields.io/badge/SQL_Project-%232-2A9D8F?style=flat-square)

SQL Project #2 of the Break Into Tech Data Analytics Certificate Course.

## Overview

Which large employers look best for workers, and how do industries compare? This project compares companies on healthcare benefits, paid time off (PTO), revenue per employee, and average employee tenure, then summarizes by industry.

## Dataset

One table, `fortune_companies`, with 43 companies. It covers industry, revenue, employees, healthcare benefits, paid time off, maternity leave, and average employee tenure. Columns used in the queries:

| Column | Meaning |
| --- | --- |
| `company_name` | Company label (for example Company FF) |
| `industry` | Industry, such as Technology or Healthcare |
| `revenue`, `employees` | Used to calculate revenue per employee |
| `healthcare_benefits` | 1 if the company offers healthcare benefits |
| `paid_time_off_days` | Paid time off days offered |
| `avg_employee_tenure` | Average employee tenure in years |

Built and queried in DB Fiddle (SQLite 3.39).

## Questions

1. Which Technology or Healthcare companies offer healthcare benefits and at least 20 paid time off days?
2. Which companies generate the most revenue per employee?
3. How do companies group by paid time off?
4. Which industries average more than 6 years of employee tenure?
5. How many companies and how much revenue does each industry have, excluding Retail?

## Key insights

- **Benefits:** 9 Technology or Healthcare companies offer healthcare benefits and at least 20 PTO days, led by Company FF (Technology, 24 days).
- **Productivity:** Companies B and R tie for the highest revenue per employee (0.174217), followed by F, E, and C.
- **PTO:** 9 companies offer Excellent PTO (22+ days), 18 offer Good PTO (17 to 21 days), and 16 offer Limited PTO (12 to 16 days).
- **Tenure:** Financials (6.9), Energy (6.87), and Manufacturing (6.68) are the industries averaging more than 6 years.
- **Revenue:** excluding Retail, Technology leads with 7 companies and 2,535.26 in total revenue, followed by Manufacturing (2,151.4) and Energy (1,616.61).

## Results

### Companies by paid time off category

| PTO category | Rule | Companies |
| --- | --- | ---: |
| Excellent PTO | 22+ days | 9 |
| Good PTO | 17 to 21 days | 18 |
| Limited PTO | 12 to 16 days | 16 |

![Companies by paid time off category](assets/fortune500_pto_categories.png)

### Industries averaging more than 6 years of tenure

| Industry | Average tenure (years) |
| --- | ---: |
| Financials | 6.9 |
| Energy | 6.87 |
| Manufacturing | 6.68 |

![Industries by average employee tenure](assets/fortune500_industry_tenure.png)

### Total revenue by industry (top 3, Retail excluded)

| Industry | Total revenue |
| --- | ---: |
| Technology (7 companies) | 2,535.26 |
| Manufacturing | 2,151.40 |
| Energy | 1,616.61 |

![Total revenue by industry](assets/fortune500_industry_revenue.png)

## Skills demonstrated

- `WHERE` with `AND`, `IN`, and `NOT IN`
- Calculated fields with `ROUND`
- `CASE` to categorize values
- `GROUP BY` with `HAVING`
- Aggregate functions, `ORDER BY`, and `LIMIT`

## Files

- [fortune_500_analysis.sql](fortune_500_analysis.sql): all 5 queries, formatted and numbered
- [assets/](assets/): charts built from the results above by [`scripts/make_other_charts.py`](../scripts/make_other_charts.py)

[Back to portfolio](../README.md)
