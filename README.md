# SQL Portfolio

**Four SQL projects and a Power BI sales dashboard. The SQL work covers retail pricing, workplace benefits, conference logistics, and music store sales. The dashboard uses the same music store data.**

![SQL](https://img.shields.io/badge/SQL-1F3A5F?style=for-the-badge&logo=postgresql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=tableau&logoColor=white)
![Python](https://img.shields.io/badge/Python-matplotlib_charts-2A9D8F?style=for-the-badge&logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-6B7280?style=for-the-badge)

The SQL projects come from the **Break Into Tech Data Analytics Certificate Course**. Each SQL folder has a README with the business context, the questions asked, the key findings, and a formatted `.sql` file with every query. The Power BI dashboard is a separate project on the Chinook data from the final SQL project.

## 📈 Tableau dashboards

Interactive dashboards built in Tableau Public. All of them are on my [Tableau Public profile](https://public.tableau.com/app/profile/sebastien.simon).

| Dashboard | What it shows |
| --- | --- |
| [World COVID Dashboard](https://public.tableau.com/app/profile/sebastien.simon/viz/WorldCOVIDDashboard_17965889853130/WorldCOVIDDashboard) | Global cases over time, deaths by continent, and cases by income group, built from Our World in Data |
| [Product and Order Analytics Dashboard](https://public.tableau.com/app/profile/sebastien.simon/viz/ProductandOrderAnalyticsDashboard_17965892980090/Dashboard1) | Daily orders by product and a US city map of February orders (13,006 orders), using data pulled with SQL |
| [Superstore Executive Overview](https://public.tableau.com/app/profile/sebastien.simon/viz/SuperstoreExecutiveOverviewDashboard_17965894861180/Dashboard1) | Sales by category and region, and profit by region, across 2.3M in sales |
| [World Happiness Report Dashboard](https://public.tableau.com/app/profile/sebastien.simon/viz/WorldHappinessReportDashboard_17965896955300/Dashboard1) | A world map of happiness scores by country and the global trend from 2015 to 2019 |

## Power BI

[Chinook Sales Dashboard](powerbi-sales-dashboard/) is a Power BI project (PBIP) on the same Chinook music store as the SQL final project. It is a star schema with DAX measures and a three-page report. Open `Chinook Sales.pbip` in Power BI Desktop on Windows. The project README has the refresh steps and the CSV totals to check against the cards. No screenshots are in the folder yet.

## 📊 Projects at a glance

| Project | Business question | Key insight | Skills |
| --- | --- | --- | --- |
| [Chinook Music Store Analysis](chinook-music-store-analysis/) (final project) | Who are the customers, which sales agents, genres, countries, and artists drive revenue? | Rock leads with 835 tracks sold, the USA brings in the most revenue (523.06), and Jane Peacock is the top agent across all years (833.04). | Joins across up to 4 tables, `GROUP BY` rankings, date filtering |
| [Chinook Sales Dashboard](powerbi-sales-dashboard/) | How do revenue, orders, genres, artists, countries, and sales agents break down in Power BI? | Same Chinook totals as the SQL project: 2328.60 revenue and 412 orders. Rock leads revenue (826.65) as well as tracks sold. | Power BI star schema, DAX time intelligence, PBIP |
| [Fortune 500 Workplace Analysis](fortune-500-analysis/) | How do large employers compare on paid time off, tenure, and revenue? | Only 9 of 43 companies offer Excellent PTO (22+ days), while 18 offer Good PTO and 16 offer Limited PTO. | `WHERE` with `IN` / `NOT IN`, `CASE`, calculated fields, `GROUP BY` with `HAVING` |
| [Climate Conference VIP Analysis](climate-conference-analysis/) | Who is attending, where are they staying, and who gives feedback to whom? | 27 of 30 VIPs have a hotel reservation, led by Marriott (11), Hyatt Downtown (9), and Four Season's (7). | `INNER`, `LEFT`, multiple, and `SELF` joins, subqueries |
| [Superstore Analysis](superstore-analysis/) | How are retail items priced, and how much stock is on hand? | Foundations project: sorting, filtering, and summarizing a product table. | `SELECT`, `WHERE`, `ORDER BY`, aggregate functions |

### Chart preview

<p align="center">
  <img src="chinook-music-store-analysis/assets/chinook_top_genres.png" width="48%" alt="Chinook top 5 genres by tracks sold">
  <img src="fortune-500-analysis/assets/fortune500_pto_categories.png" width="48%" alt="Fortune 500 companies by paid time off category">
</p>

## 🧰 Skills matrix

| SQL skill | Superstore | Fortune 500 | Climate Conference | Chinook |
| --- | :---: | :---: | :---: | :---: |
| `SELECT`, `WHERE`, `ORDER BY`, `LIMIT` | ✅ | ✅ | ✅ | ✅ |
| Aggregates (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) | ✅ | ✅ | ✅ | ✅ |
| `GROUP BY` | | ✅ | ✅ | ✅ |
| `HAVING` | | ✅ | | |
| `IN` / `NOT IN` | | ✅ | | |
| Calculated fields and `ROUND` | | ✅ | | ✅ |
| `CASE` categorization | | ✅ | | |
| `INNER JOIN` | | | ✅ | ✅ |
| `LEFT JOIN` | | | ✅ | ✅ |
| Joins across 3+ tables | | | ✅ | ✅ |
| `SELF JOIN` | | | ✅ | |
| Subqueries | | | ✅ | |
| Table aliases and string concatenation | | | ✅ | ✅ |
| Date filtering with `LIKE`, `DISTINCT` | | | | ✅ |

## 🛠️ Tools used

- **SQL (SQLite dialect)** for all analysis
- **DB Fiddle** to run the Superstore, Fortune 500, and Climate Conference queries
- **SQLite** to run the Chinook queries locally and compute chart data
- **Python and matplotlib** to draw the charts in each project's `assets/` folder (scripts in [`scripts/`](scripts/))
- **Tableau Public** for interactive dashboards (see [Tableau dashboards](#-tableau-dashboards))
- **Power BI Desktop** for the Chinook sales project (see [Power BI](#power-bi))

## ▶️ How to run

**Any project in DB Fiddle**

1. Open [db-fiddle.com](https://www.db-fiddle.com/) and choose **SQLite**.
2. Load the course dataset for the project (the datasets belong to the course and are not stored in this repo).
3. Paste a query from the project's `.sql` file and click **Run**.

**Chinook locally**

```bash
sqlite3 chinook.db < chinook-music-store-analysis/chinook_analysis.sql
```

This needs the Chinook SQLite database file (`chinook.db`) in the current folder.

**Regenerate the charts**

```bash
pip install matplotlib
python scripts/make_chinook_charts.py path/to/chinook.db
python scripts/make_other_charts.py
```

The Chinook charts are computed from the database. The Fortune 500 and Climate Conference charts use the verified results listed in those project READMEs.

**Chinook Power BI totals**

```bash
python powerbi-sales-dashboard/validate_sales.py
```

Opening the report itself is a Windows step. See [powerbi-sales-dashboard/README.md](powerbi-sales-dashboard/README.md).

## 📁 Repository structure

```text
sql-portfolio/
├── chinook-music-store-analysis/
├── climate-conference-analysis/
├── fortune-500-analysis/
├── powerbi-sales-dashboard/
├── superstore-analysis/
├── scripts/
├── LICENSE
└── README.md
```

Each project folder contains a `README.md`, a formatted `.sql` file, and (where available) an `assets/` folder with charts.

## 👤 About

**Sebastien Simon**

GitHub: [github.com/sebastiensimon1](https://github.com/sebastiensimon1)
