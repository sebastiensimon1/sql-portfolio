# 🌍 Climate Conference VIP Analysis

![SQL](https://img.shields.io/badge/SQL-1F3A5F?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![Project 3](https://img.shields.io/badge/SQL_Project-%233-2A9D8F?style=flat-square)

SQL Project #3 of the Break Into Tech Data Analytics Certificate Course.

## Overview

A conference team needs to know who is presenting, where each VIP is staying, and who is responsible for feedback. This project answers those questions by combining four related tables, which makes it the portfolio's main joins and subqueries project.

## Dataset

A relational conference database with four tables, built in DB Fiddle (SQLite). Columns used in the queries:

| Table | Rows | Columns used |
| --- | ---: | --- |
| `vips` | 30 | member_id, first_name, last_name, event, assoc_type, member_since, provides_feedback_to |
| `reservations` | n/a | member_id, hotel, welcome_rsvp, dinner_rsvp |
| `events` | n/a | event_id, event_name, event_type |
| `hotels` | n/a | hotel_id, hotel_name |

## Questions

1. Which event does each VIP present at, including VIPs without one? (`LEFT JOIN`)
2. Which VIPs have reserved a hotel, and where? (`INNER JOIN` across three tables)
3. What is each VIP's full itinerary (event, event type, hotel, welcome and dinner RSVPs)? (multiple `LEFT JOIN`s)
4. Who writes feedback for whom? (`SELF JOIN`)
5. How many VIPs come from each type of association? (`GROUP BY`)
6. Which VIPs have been members longer than average? (subquery)

## Key insights

- **Events:** all 30 VIPs are listed, and 6 have no assigned event.
- **Hotels:** 27 VIPs have reservations: 11 at Marriott, 9 at Hyatt Downtown, and 7 at Four Season's.
- **Itinerary:** the 30-row itinerary also surfaces VIPs with an event but no reservation.
- **Feedback:** 24 feedback pairings, such as Amina Al-Hassan writing feedback for Harper Roy.
- **Associations:** education 11, government 10, research 5, private 4.
- **Tenure:** 16 VIPs have been members longer than average, from Denny Johnson (member since 1987) to three members who joined in 2008.

## Results

### VIPs by association type

| Association type | VIPs |
| --- | ---: |
| Education | 11 |
| Government | 10 |
| Research | 5 |
| Private | 4 |

![VIPs by association type](assets/climate_vips_by_association.png)

### VIPs with a reservation, by hotel

| Hotel | VIPs |
| --- | ---: |
| Marriott | 11 |
| Hyatt Downtown | 9 |
| Four Season's | 7 |

![VIPs with a reservation by hotel](assets/climate_hotel_reservations.png)

## Skills demonstrated

- `INNER`, `LEFT`, multiple, and `SELF` joins
- Table aliases and string concatenation
- Subqueries (comparing each VIP to the average member year)
- `GROUP BY` with `COUNT`

## Files

- [climate_conference_analysis.sql](climate_conference_analysis.sql): all 6 queries, formatted and numbered
- [assets/](assets/): charts built from the results above by [`scripts/make_other_charts.py`](../scripts/make_other_charts.py)

[Back to portfolio](../README.md)
