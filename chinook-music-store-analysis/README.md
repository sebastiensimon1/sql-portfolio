# Chinook Music Store Analysis

Final SQL project analyzing the Chinook digital music store database (SQLite, 11 tables) covering customers, employees, invoices, invoice line items, tracks, albums, artists, genres, and media types.

## Key findings

- **Customers:** 46 customers are outside the US, and the store bills to 24 distinct countries.
- **2009 sales:** 83 invoices totaling 449.46.
- **Sales agents:** across all years, Jane Peacock leads with 833.04 in sales, followed by Margaret Park (775.40) and Steve Johnson (720.16). Steve Johnson was the top agent in 2009 (164.34).
- **Genres:** Rock is the best-selling genre by tracks sold (835), followed by Latin (386) and Metal (264).
- **Countries:** the USA brings in the most revenue (523.06), then Canada (303.96) and France (195.10).
- **Artists:** Iron Maiden earns the most revenue (138.60), then U2 (105.93) and Metallica (90.09).

## Questions answered

14 assigned questions plus 3 of my own, from simple filters to joins across up to five tables and grouped revenue rankings. Full list and queries in [chinook_analysis.sql](chinook_analysis.sql).

## Skills used

Multi-table `INNER` and `LEFT` joins, table aliases, string concatenation, date filtering with `LIKE`, `GROUP BY` with `SUM` and `COUNT`, `ROUND`, `ORDER BY` with `LIMIT`.
