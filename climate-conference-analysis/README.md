# Climate Conference VIP Analysis

An analysis of a relational conference database with four tables: `vips` (30 members), `reservations`, `events`, and `hotels`. Built in DB Fiddle (SQLite).

## Questions and findings

1. **Which event does each VIP present at, including VIPs without one?** (LEFT JOIN)
   All 30 VIPs listed; 6 have no assigned event.
2. **Which VIPs have reserved a hotel, and where?** (INNER JOIN across three tables)
   27 VIPs have reservations: 11 at Marriott, 9 at Hyatt Downtown, and 7 at Four Season's.
3. **What is each VIP's full itinerary (event, event type, hotel, welcome and dinner RSVPs)?** (multiple LEFT JOINs)
   A 30-row itinerary that also surfaces VIPs with an event but no reservation.
4. **Who writes feedback for whom?** (SELF JOIN)
   24 feedback pairings, such as Amina Al-Hassan writing feedback for Harper Roy.
5. **How many VIPs come from each type of association?** (GROUP BY)
   Education 11, government 10, research 5, private 4.
6. **Which VIPs have been members longer than average?** (subquery)
   16 VIPs, from Denny Johnson (member since 1987) to three members who joined in 2008.

## Skills used

`INNER`, `LEFT`, multiple, and `SELF` joins; table aliases; string concatenation; subqueries; `GROUP BY` with `COUNT`.

## Queries

See [climate_conference_analysis.sql](climate_conference_analysis.sql).
