# 🛒 Superstore Analysis

![SQL](https://img.shields.io/badge/SQL-1F3A5F?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![Project 1](https://img.shields.io/badge/SQL_Project-%231-2A9D8F?style=flat-square)

SQL Project #1 of the Break Into Tech Data Analytics Certificate Course.

## Overview

A first project on the fundamentals: take a retail product table and answer basic pricing and inventory questions with `SELECT`, filters, sorting, and aggregate functions.

## Dataset

One table, `superstore`, built in DB Fiddle (SQLite), with item names, categories, prices, and stock quantities. Columns used in the queries:

| Column | Meaning |
| --- | --- |
| `item_name` | Product name |
| `category` | Product category, such as Kitchen Supplies |
| `price` | Item price |
| `stock_quantity` | Units in stock |

## Questions

1. List every item and its price, from cheapest to most expensive.
2. What is the average price across all items?
3. For the Kitchen Supplies category, how many items are there, and what are the average, lowest, and highest prices?
4. How many air purifiers are in stock?

## Approach

1. Preview the table with `SELECT * ... LIMIT 5` to understand the columns.
2. Break each question into parts: columns needed, filters, and calculations.
3. Draft the query skeleton, then fill in the filters and aggregate functions.

## Skills demonstrated

- `SELECT` and `LIMIT` to preview data
- `ORDER BY` to sort results
- `WHERE` to filter by category and item
- Aggregate functions: `COUNT`, `AVG`, `MIN`, `MAX`, `SUM`

## Files

- [superstore_analysis.sql](superstore_analysis.sql): all queries, formatted and numbered

[Back to portfolio](../README.md)
