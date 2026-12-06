# 🎵 Chinook Music Store Analysis

![SQL](https://img.shields.io/badge/SQL-1F3A5F?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![Final project](https://img.shields.io/badge/Final_project-2A9D8F?style=flat-square)

Final SQL project of the Break Into Tech Data Analytics Certificate Course.

## Overview

Chinook is a digital music store. This project answers the questions a sales manager would ask: where customers are, how much each sales agent sells, and which genres, countries, and artists bring in the most revenue. It moves from simple filters to joins across up to four tables and grouped revenue rankings.

## Dataset

The Chinook database (SQLite) has 11 tables. Row counts below were checked against the database.

| Table | Rows | Main columns |
| --- | ---: | --- |
| `customers` | 59 | CustomerId, FirstName, LastName, Country, SupportRepId |
| `employees` | 8 | EmployeeId, FirstName, LastName, Title, ReportsTo |
| `invoices` | 412 | InvoiceId, CustomerId, InvoiceDate, BillingCountry, Total |
| `invoice_items` | 2,240 | InvoiceLineId, InvoiceId, TrackId, UnitPrice, Quantity |
| `tracks` | 3,503 | TrackId, Name, AlbumId, MediaTypeId, GenreId |
| `albums` | 347 | AlbumId, Title, ArtistId |
| `artists` | 275 | ArtistId, Name |
| `genres` | 25 | GenreId, Name |
| `media_types` | 5 | MediaTypeId, Name |
| `playlists` | 18 | PlaylistId, Name |
| `playlist_track` | 8,715 | PlaylistId, TrackId |

Invoices run from 2009-01-01 to 2013-12-22.

## Questions

14 assigned questions plus 3 of my own:

1. Which customers are outside the US? Which are from Brazil, and what invoices do the Brazilian customers have?
2. Which employees are Sales Support Agents, and which invoices does each handle?
3. What are the total, customer, country, and sales agent for every invoice?
4. How many invoices and how much in sales were there in 2009?
5. What track and artist is on each invoice line, and what are the album, media type, and genre for every track?
6. What are total sales by sales agent, and who was the top agent in 2009?
7. Extra: top genres by tracks sold, top countries by revenue, and top artists by revenue.

The full list of 17 queries is in [chinook_analysis.sql](chinook_analysis.sql).

## Key insights

- **Customers:** 46 customers are outside the US, and invoices are billed to 24 distinct countries. 5 customers are in Brazil, with 35 invoices between them.
- **2009 sales:** 83 invoices totaling 449.46.
- **Sales agents:** across all years, Jane Peacock leads with 833.04 in sales, followed by Margaret Park (775.40) and Steve Johnson (720.16). In 2009, Steve Johnson was the top agent (164.34).
- **Genres:** Rock is the best-selling genre by tracks sold (835), followed by Latin (386) and Metal (264).
- **Countries:** the USA brings in the most revenue (523.06), then Canada (303.96) and France (195.10).
- **Artists:** Iron Maiden earns the most revenue (138.60), then U2 (105.93) and Metallica (90.09).

## Results

### Total sales by sales agent

| Rank | Sales agent | Total sales (all years) | Total sales (2009) |
| ---: | --- | ---: | ---: |
| 1 | Jane Peacock | 833.04 | 123.75 |
| 2 | Margaret Park | 775.40 | 161.37 |
| 3 | Steve Johnson | 720.16 | 164.34 |

![Total sales by sales agent](assets/chinook_sales_by_agent.png)

### Top 5 genres by tracks sold

| Rank | Genre | Tracks sold |
| ---: | --- | ---: |
| 1 | Rock | 835 |
| 2 | Latin | 386 |
| 3 | Metal | 264 |
| 4 | Alternative & Punk | 244 |
| 5 | Jazz | 80 |

![Top 5 genres by tracks sold](assets/chinook_top_genres.png)

### Top 5 countries by revenue

| Rank | Country | Revenue |
| ---: | --- | ---: |
| 1 | USA | 523.06 |
| 2 | Canada | 303.96 |
| 3 | France | 195.10 |
| 4 | Brazil | 190.10 |
| 5 | Germany | 156.48 |

![Top 5 countries by revenue](assets/chinook_top_countries.png)

### Top 5 artists by revenue

| Rank | Artist | Revenue |
| ---: | --- | ---: |
| 1 | Iron Maiden | 138.60 |
| 2 | U2 | 105.93 |
| 3 | Metallica | 90.09 |
| 4 | Led Zeppelin | 86.13 |
| 5 | Lost | 81.59 |

![Top 5 artists by revenue](assets/chinook_top_artists.png)

## Skills demonstrated

- Multi-table `INNER` and `LEFT` joins (up to 4 tables) with table aliases
- String concatenation for readable names
- Date filtering with `LIKE`
- `GROUP BY` with `SUM` and `COUNT`, `ROUND`, and `DISTINCT`
- `ORDER BY` with `LIMIT` for rankings

## Files

- [chinook_analysis.sql](chinook_analysis.sql): all 17 queries, formatted and numbered
- [assets/](assets/): charts generated from the database by [`scripts/make_chinook_charts.py`](../scripts/make_chinook_charts.py)

[Back to portfolio](../README.md)
