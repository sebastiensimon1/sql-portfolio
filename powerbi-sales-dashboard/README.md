# Chinook Sales Dashboard

![Power BI](https://img.shields.io/badge/Power_BI-PBIP-F2C811?style=flat-square&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-measures-1F3A5F?style=flat-square)
![CSV](https://img.shields.io/badge/CSV-import-2A9D8F?style=flat-square)

A Power BI report on the Chinook digital music store. It answers the same sales questions as the [Chinook SQL project](../chinook-music-store-analysis/) and is meant to be opened, refreshed, and walked through in an interview.

The project is stored as a Power BI project (PBIP): `Chinook Sales.pbip`, a semantic model in TMDL, and a report in the PBIR format (one JSON file per page and visual). Power BI Desktop opens the `.pbip` file directly. There is no `.pbix` in this folder.

No screenshots are included. The report has not been rendered in Power BI Desktop in this repository. The totals below were computed from the CSV files by [`validate_sales.py`](validate_sales.py).

## Business questions

1. How much revenue did the store take, across how many orders, and what is a typical order worth?
2. How does monthly revenue move from 2009 through 2013, and how does each year compare with the year before?
3. Which genres, artists, and media types account for the sales?
4. Which countries and sales agents bring in the revenue?

## Data

The CSVs are a star-schema extract of the [Chinook Database](https://github.com/lerocha/chinook-database), release v1.4.5, by Luis Rocha. Chinook is MIT licensed. The copyright and permission notice is in [`data/CHINOOK-LICENSE.md`](data/CHINOOK-LICENSE.md). That license allows these files to be copied with the notice.

The SQL project in this repo uses a course copy of Chinook with lowercase table names. This folder starts from the official v1.4.5 SQLite file. The checked totals match that SQL project: 2009 sales of 449.46 on 83 invoices, Jane Peacock at 833.04, the USA at 523.06, and Rock at 835 tracks sold.

| File | Rows | Grain |
| --- | ---: | --- |
| `data/sales.csv` | 2,240 | One invoice line |
| `data/customer.csv` | 59 | One customer |
| `data/track.csv` | 3,503 | One track, with album, artist, genre, and media type |
| `data/sales_agent.csv` | 3 | One sales support agent |
| `data/date.csv` | 1,826 | One day, 2009-01-01 through 2013-12-31 |

Invoice lines run from 2009-01-01 through 2013-12-22. Every line has quantity 1. `LineAmount` is quantity times unit price. The sum of `LineAmount` is 2328.60, the same figure as the sum of invoice totals.

The track file is the full catalog, including tracks that never sold. The date file has every day in the five years, including days with no invoices, so time intelligence has a continuous calendar. 2012 is a leap year, which is why the date table has 1,826 rows rather than 1,825.

`export_chinook_csvs.py` rebuilds the CSVs from the v1.4.5 SQLite release. You do not need to run it to open the report.

## Model

`Sales` is the fact table, at invoice-line grain. The other tables are dimensions. Relationships are many-to-one, from `Sales` to each dimension, and filter in one direction.

```mermaid
erDiagram
    Date ||--o{ Sales : "InvoiceDate to Date"
    Customer ||--o{ Sales : "CustomerId"
    Track ||--o{ Sales : "TrackId"
    SalesAgent ||--o{ Sales : "EmployeeId"
```

`Sales Agent` is the table name in the model. The diagram label omits the space.

`Date` is marked as a date table (`dataCategory: Time` in `Date.tmdl`, with `Date` as the key). Auto date/time is off, so Desktop does not add a second hidden date table. `Month` sorts by `MonthNumber`. `Year Month` sorts by `YearMonthNumber`. A hierarchy named Date Hierarchy goes Year, Quarter, Month, Date.

Fact columns are hidden. The report uses measures, and implicit measures are discouraged.

Each table is an import-mode Power Query that reads one CSV. The queries share a text parameter, `DataFolder`, defined in `Chinook Sales.SemanticModel/definition/expressions.tmdl`. The parameter is required, so Desktop asks for it. The value stored in the file is a placeholder:

`C:\ReplaceWithYourFolder\powerbi-sales-dashboard\data\`

It must be the full path of the `data` folder on your machine, with a trailing slash. Until you set that path and refresh, the report has no rows. The data cache is not in git.

## Measures

All 12 measures are on `Sales`.

| Measure | Folder | What it returns |
| --- | --- | --- |
| Total Revenue | Sales | Sum of `LineAmount` |
| Total Orders | Sales | Distinct `InvoiceId` values |
| Tracks Sold | Sales | Sum of `Quantity` |
| Average Order Value | Sales | Total Revenue divided by Total Orders |
| Customer Count | Sales | Distinct `CustomerId` values on the fact table |
| Tracks per Order | Sales | Tracks Sold divided by Total Orders |
| Revenue Previous Year | Time | Total Revenue shifted one year with `SAMEPERIODLASTYEAR` |
| Revenue YoY % | Time | Change versus Revenue Previous Year |
| Revenue MoM % | Time | Change versus the previous month with `DATEADD` |
| Artist Rank | Catalog | Dense rank of `Track[Artist]` by Total Revenue |
| Top 10 Artist Revenue | Catalog | Total Revenue when the artist rank is 1 to 10, otherwise blank |
| % of Total Revenue | Catalog | Share of Total Revenue inside the slicer context, ignoring the visual's own row filter |

Read Revenue YoY % on the year table, one row per year. Read Revenue MoM % on the month table, one row per month. A card with no date filter is the wrong place for either measure: with no date in context, the functions shift the whole calendar, not a single year or month.

2009 YoY % is blank because 2008 is not in the date table. January 2009 MoM % is blank for the same reason.

## Report pages

The report is 1280 by 720. Three pages:

1. **Executive overview.** KPI cards for revenue, orders, average order value, customers, and tracks sold. Slicers for year, country, and sales agent. A monthly revenue line. A year table with prior-year revenue and YoY %. A month table with MoM %.
2. **Catalog.** Slicers for genre, media type, and year. Revenue by genre, a top-10 artist bar (the measure blanks everyone else), a media-type donut, and an artist table with rank, tracks sold, revenue, and percent of total.
3. **Customers.** Slicers for country, sales agent, and year. Revenue by country, revenue by the three agents, and a country table with customer count, orders, revenue, and average order value.

The year slicer is synced across all three pages. Country and sales agent are synced between Executive overview and Customers.

## Numbers to check after refresh

These are the values [`validate_sales.py`](validate_sales.py) computes from the CSVs. After you refresh, with no slicer selected, the overview cards should match the first table. The year table and the 2010-01 row of the month table should match the later tables. Currency is formatted to cents. Percents are formatted to two decimal places.

| Card | Value |
| --- | ---: |
| Total Revenue | 2328.60 |
| Total Orders | 412 |
| Tracks Sold | 2240 |
| Customer Count | 59 |
| Average Order Value | 5.65 |

Tracks per Order is 5.44. It is in the model and not on a card.

| Year | Orders | Revenue | YoY % |
| --- | ---: | ---: | ---: |
| 2009 | 83 | 449.46 | blank |
| 2010 | 83 | 481.45 | 7.12% |
| 2011 | 83 | 469.58 | -2.47% |
| 2012 | 83 | 477.53 | 1.69% |
| 2013 | 80 | 450.58 | -5.64% |

2013 has 80 invoices and the last invoice date is 2013-12-22, so that YoY % compares a slightly shorter year with all of 2012.

| Month | Revenue | Compared with | MoM % |
| --- | ---: | --- | ---: |
| 2009-12 | 37.62 |  |  |
| 2010-01 | 52.62 | 2009-12 | 39.87% |

2010-01 is the 13th data row of the month table when it is sorted oldest first.

| Check | Result |
| --- | --- |
| Top 5 genres by tracks sold | Rock 835, Latin 386, Metal 264, Alternative & Punk 244, Jazz 80 |
| Top 5 genres by revenue | Rock 826.65, Latin 382.14, Metal 261.36, Alternative & Punk 241.56, TV Shows 93.53 |
| Top 5 artists by revenue | Iron Maiden 138.60, U2 105.93, Metallica 90.09, Led Zeppelin 86.13, Lost 81.59 |
| Iron Maiden share of revenue | 5.95% |
| Top 5 countries by revenue | USA 523.06, Canada 303.96, France 195.10, Brazil 190.10, Germany 156.48 |
| Sales agents | Jane Peacock 833.04, Margaret Park 775.40, Steve Johnson 720.16 |

Genre rank 5 is not the same on the two lists. By tracks sold it is Jazz. By revenue it is TV Shows. The genre bar is sorted by revenue.

Run the check from this folder, or from the repo root:

```bash
python powerbi-sales-dashboard/validate_sales.py
```

The script exits with an error if a total changes or if a measure, relationship, or visual field points at a missing column.

## Open it in Power BI Desktop

You need Windows and the current Power BI Desktop. A Power BI Pro license is not required to open this project and refresh it locally. There is no Power BI Desktop build for the environment that produced these files, so the steps below are the ones to run on your machine.

PBIP, TMDL, and the enhanced report format (PBIR) are generally available (September 2026). File, Open should accept `Chinook Sales.pbip`.

If Desktop does not treat the file as a project, turn the preview option on and restart:

1. File, Options and settings, Options, Preview features.
2. Enable **Power BI project (.pbip) save format**.
3. If the page still shows **Store semantic model using TMDL format** and **Store reports using enhanced metadata format (PBIR)**, enable those too.
4. Restart Power BI Desktop.

Then:

1. Clone or unzip this repo to a local folder. A short path is safer. Windows limits a project path to 260 characters by default.
2. File, Open, and choose `powerbi-sales-dashboard/Chinook Sales.pbip`. You can also open `Chinook Sales.Report/definition.pbir`. Do not open the folder itself.
3. When Desktop asks for the `DataFolder` parameter, set it to the full path of the `data` folder, including the trailing slash. Example shape, not a real path on a particular PC: `C:\Users\YourName\sql-portfolio\powerbi-sales-dashboard\data\`
4. If the dialog does not appear, use Home, Transform data, Edit parameters, set `DataFolder`, then Close and Apply.
5. Home, Refresh. The report stays empty until this refresh finishes, because the imported cache is not stored in the repo.
6. If a privacy prompt appears, set the folder source to Public and continue. There is only one data source.
7. In Model view, confirm `Date` shows the date-table icon. If it does not, right-click `Date`, choose Mark as date table, and pick the `Date` column. Year-over-year and month-over-month need that mark.
8. Compare the overview cards, the year table, and the 2010-01 row of the month table with the tables in this README. Leave the slicers cleared for the card check.

To set the path before opening, edit `Chinook Sales.SemanticModel/definition/expressions.tmdl`. In that file each backslash is written twice, so a path `C:\data\` is stored as `C:\\data\\`. The parameter dialog shows the normal Windows path, with single backslashes.

Desktop writes a local cache under `.pbi/` when you save. Those files are listed in the repo `.gitignore`. Do not commit `cache.abf` or `localSettings.json`.

## Screenshots

No screenshots are included yet. Nothing in this folder is a picture of the report, and this README does not describe colors, layout pixel positions, or visual formatting as if they had been checked on screen.

After the refresh succeeds, capture the three pages and add the files here:

- Executive overview: `assets/overview.png` (not added)
- Catalog: `assets/catalog.png` (not added)
- Customers: `assets/customers.png` (not added)

Create the `assets` folder when you add the images, then replace the "not added" notes above.

## Files

- `Chinook Sales.pbip`: shortcut that opens the report and the model
- `Chinook Sales.SemanticModel/`: TMDL model, relationships, and the `DataFolder` parameter
- `Chinook Sales.Report/`: PBIR report (pages, visuals, and `definition.pbir`)
- `data/`: CSV files and the Chinook license notice
- `validate_sales.py`: recomputes the totals and checks model references
- `export_chinook_csvs.py`: optional rebuild of the CSVs from the upstream SQLite release

[Back to portfolio](../README.md)
