#!/usr/bin/env python3
"""Rebuild the dashboard CSVs from the official Chinook SQLite release.

The Power BI model does not read this database. It imports the CSVs in data/.
Run this only if you need to regenerate those files.

    python export_chinook_csvs.py

Downloads Chinook_Sqlite.sqlite v1.4.5 from the lerocha/chinook-database release
into a temp file, then writes data/*.csv. The SQLite file is not kept.
"""

from __future__ import annotations

import csv
import datetime as dt
import sqlite3
import tempfile
import urllib.request
from decimal import Decimal
from pathlib import Path

RELEASE_URL = (
    "https://github.com/lerocha/chinook-database/releases/download/"
    "v1.4.5/Chinook_Sqlite.sqlite"
)
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

MONEY = Decimal("0.01")


def money(value: str) -> str:
    return str(Decimal(value).quantize(MONEY))


def write_csv(path: Path, headers: list[str], rows: list[tuple]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(rows)


def export(connection: sqlite3.Connection) -> None:
    cursor = connection.cursor()
    DATA.mkdir(parents=True, exist_ok=True)

    sales = []
    for row in cursor.execute(
        """
        SELECT
            il.InvoiceLineId,
            il.InvoiceId,
            i.CustomerId,
            il.TrackId,
            c.SupportRepId,
            substr(i.InvoiceDate, 1, 10),
            il.Quantity,
            printf('%.2f', il.UnitPrice),
            printf('%.2f', il.Quantity * il.UnitPrice)
        FROM InvoiceLine il
        JOIN Invoice i ON i.InvoiceId = il.InvoiceId
        JOIN Customer c ON c.CustomerId = i.CustomerId
        ORDER BY il.InvoiceLineId
        """
    ):
        sales.append(
            (
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6],
                money(row[7]),
                money(row[8]),
            )
        )
    write_csv(
        DATA / "sales.csv",
        [
            "InvoiceLineId",
            "InvoiceId",
            "CustomerId",
            "TrackId",
            "EmployeeId",
            "InvoiceDate",
            "Quantity",
            "UnitPrice",
            "LineAmount",
        ],
        sales,
    )

    customers = []
    for row in cursor.execute(
        """
        SELECT
            CustomerId,
            FirstName || ' ' || LastName,
            COALESCE(City, ''),
            COALESCE(State, ''),
            Country,
            COALESCE(PostalCode, '')
        FROM Customer
        ORDER BY CustomerId
        """
    ):
        customers.append(row)
    write_csv(
        DATA / "customer.csv",
        ["CustomerId", "Customer", "City", "State", "Country", "PostalCode"],
        customers,
    )

    tracks = []
    for row in cursor.execute(
        """
        SELECT
            t.TrackId,
            t.Name,
            al.Title,
            ar.Name,
            g.Name,
            m.Name
        FROM Track t
        JOIN Album al ON al.AlbumId = t.AlbumId
        JOIN Artist ar ON ar.ArtistId = al.ArtistId
        JOIN Genre g ON g.GenreId = t.GenreId
        JOIN MediaType m ON m.MediaTypeId = t.MediaTypeId
        ORDER BY t.TrackId
        """
    ):
        tracks.append(row)
    write_csv(
        DATA / "track.csv",
        ["TrackId", "Track", "Album", "Artist", "Genre", "MediaType"],
        tracks,
    )

    agents = []
    for row in cursor.execute(
        """
        SELECT
            EmployeeId,
            FirstName || ' ' || LastName,
            Title,
            COALESCE(City, ''),
            Country
        FROM Employee
        WHERE Title = 'Sales Support Agent'
        ORDER BY EmployeeId
        """
    ):
        agents.append(row)
    write_csv(
        DATA / "sales_agent.csv",
        ["EmployeeId", "Agent", "Title", "City", "Country"],
        agents,
    )

    first = dt.date(2009, 1, 1)
    last = dt.date(2013, 12, 31)
    month_names = (
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    )
    dates = []
    day = first
    while day <= last:
        dates.append(
            (
                day.isoformat(),
                day.year,
                f"Q{(day.month - 1) // 3 + 1}",
                day.month,
                month_names[day.month - 1],
                day.year * 100 + day.month,
                f"{day.year:04d}-{day.month:02d}",
                day.day,
            )
        )
        day += dt.timedelta(days=1)
    write_csv(
        DATA / "date.csv",
        [
            "Date",
            "Year",
            "Quarter",
            "MonthNumber",
            "Month",
            "YearMonthNumber",
            "YearMonth",
            "Day",
        ],
        dates,
    )

    print(f"Wrote {len(sales)} sales rows, {len(customers)} customers, {len(tracks)} tracks, {len(agents)} agents, {len(dates)} dates")


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        sqlite_path = Path(tmp) / "Chinook_Sqlite.sqlite"
        print(f"Downloading {RELEASE_URL}")
        urllib.request.urlretrieve(RELEASE_URL, sqlite_path)
        connection = sqlite3.connect(sqlite_path)
        try:
            export(connection)
        finally:
            connection.close()


if __name__ == "__main__":
    main()
