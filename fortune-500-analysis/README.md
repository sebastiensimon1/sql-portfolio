# Fortune 500 Workplace Analysis

An analysis of a 43-company table (`fortune_companies`) covering industry, revenue, employees, healthcare benefits, paid time off, maternity leave, and average employee tenure. Built in DB Fiddle (SQLite 3.39).

## Questions and findings

1. **Which Technology or Healthcare companies offer healthcare benefits and at least 20 paid time off days?**
   9 companies qualify, led by Company FF (Technology, 24 days).
2. **Which companies generate the most revenue per employee?**
   Companies B and R tie at the top (0.174217), followed by F, E, and C.
3. **How do companies group by paid time off?**
   9 offer Excellent PTO (22+ days), 18 Good PTO (17 to 21 days), and 16 Limited PTO (12 to 16 days).
4. **Which industries average more than 6 years of employee tenure?**
   Financials (6.9), Energy (6.87), and Manufacturing (6.68).
5. **How many companies and how much revenue does each industry have, excluding Retail?**
   Technology leads with 7 companies and 2,535.26 in total revenue, followed by Manufacturing (2,151.4) and Energy (1,616.61).

## Skills used

`WHERE` with `AND`, `IN`, and `NOT IN`; calculated fields with `ROUND`; `CASE` categorization; `GROUP BY` with `HAVING`; aggregate functions; `ORDER BY` and `LIMIT`.

## Queries

See [fortune_500_analysis.sql](fortune_500_analysis.sql).
