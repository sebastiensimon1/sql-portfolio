#!/usr/bin/env python3
"""Check Chinook sales CSVs and the Power BI project that reads them.

The headline numbers are computed from data/*.csv. They are the figures the
Power BI cards and tables should show after a refresh, with no slicers applied,
except where a year or month filter is named below.

    python validate_sales.py

The script also checks that every TMDL measure, relationship, and report field
points at a table, column, or measure that exists in the project.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
MODEL = ROOT / "Chinook Sales.SemanticModel" / "definition"
REPORT = ROOT / "Chinook Sales.Report"
MONEY = Decimal("0.01")
CENT = Decimal("0.01")


def money(value: str) -> Decimal:
    return Decimal(value).quantize(MONEY)


def percent(numerator: Decimal, denominator: Decimal) -> Decimal:
    return (numerator / denominator * Decimal(100)).quantize(CENT, rounding=ROUND_HALF_UP)


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def check_numbers() -> None:
    sales = read_csv("sales.csv")
    customers = read_csv("customer.csv")
    tracks = read_csv("track.csv")
    agents = read_csv("sales_agent.csv")
    dates = read_csv("date.csv")

    revenue = sum(money(row["LineAmount"]) for row in sales)
    orders = len({row["InvoiceId"] for row in sales})
    tracks_sold = sum(int(row["Quantity"]) for row in sales)
    customer_ids = {row["CustomerId"] for row in sales}
    years: dict[str, list[dict[str, str]]] = defaultdict(list)
    months: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))
    for row in sales:
        years[row["InvoiceDate"][:4]].append(row)
        months[row["InvoiceDate"][:7]] += money(row["LineAmount"])

    assert revenue == Decimal("2328.60"), revenue
    assert len(sales) == 2240
    assert orders == 412
    assert tracks_sold == 2240
    assert set(row["Quantity"] for row in sales) == {"1"}
    assert len(customer_ids) == 59
    assert len(customers) == 59
    assert len(tracks) == 3503
    assert len(agents) == 3
    assert len(dates) == 1826
    assert dates[0]["Date"] == "2009-01-01"
    assert dates[-1]["Date"] == "2013-12-31"
    assert min(row["InvoiceDate"] for row in sales) == "2009-01-01"
    assert max(row["InvoiceDate"] for row in sales) == "2013-12-22"

    year_revenue = {
        year: sum(money(row["LineAmount"]) for row in rows) for year, rows in years.items()
    }
    year_orders = {year: len({row["InvoiceId"] for row in rows}) for year, rows in years.items()}
    expected_years = {
        "2009": (83, Decimal("449.46")),
        "2010": (83, Decimal("481.45")),
        "2011": (83, Decimal("469.58")),
        "2012": (83, Decimal("477.53")),
        "2013": (80, Decimal("450.58")),
    }
    for year, (expected_orders, expected_revenue) in expected_years.items():
        assert year_orders[year] == expected_orders, (year, year_orders[year])
        assert year_revenue[year] == expected_revenue, (year, year_revenue[year])

    yoy = {
        "2010": Decimal("7.12"),
        "2011": Decimal("-2.47"),
        "2012": Decimal("1.69"),
        "2013": Decimal("-5.64"),
    }
    for year, expected in yoy.items():
        previous = str(int(year) - 1)
        actual = percent(year_revenue[year] - year_revenue[previous], year_revenue[previous])
        assert actual == expected, (year, actual)

    assert months["2009-12"] == Decimal("37.62")
    assert months["2010-01"] == Decimal("52.62")
    mom_jan_2010 = percent(months["2010-01"] - months["2009-12"], months["2009-12"])
    assert mom_jan_2010 == Decimal("39.87"), mom_jan_2010

    aov = (revenue / Decimal(orders)).quantize(CENT, rounding=ROUND_HALF_UP)
    tracks_per_order = (Decimal(tracks_sold) / Decimal(orders)).quantize(CENT, rounding=ROUND_HALF_UP)
    assert aov == Decimal("5.65")
    assert tracks_per_order == Decimal("5.44")

    track_by_id = {row["TrackId"]: row for row in tracks}
    agent_by_id = {row["EmployeeId"]: row["Agent"] for row in agents}
    customer_by_id = {row["CustomerId"]: row for row in customers}

    genre_revenue: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))
    genre_qty: dict[str, int] = defaultdict(int)
    artist_revenue: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))
    country_revenue: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))
    agent_revenue: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))
    for row in sales:
        track = track_by_id[row["TrackId"]]
        amount = money(row["LineAmount"])
        genre_revenue[track["Genre"]] += amount
        genre_qty[track["Genre"]] += int(row["Quantity"])
        artist_revenue[track["Artist"]] += amount
        country_revenue[customer_by_id[row["CustomerId"]]["Country"]] += amount
        agent_revenue[agent_by_id[row["EmployeeId"]]] += amount

    def top(pairs: list[tuple], count: int = 5) -> list[tuple]:
        return sorted(pairs, key=lambda item: item[1], reverse=True)[:count]

    assert top(list(genre_qty.items())) == [
        ("Rock", 835),
        ("Latin", 386),
        ("Metal", 264),
        ("Alternative & Punk", 244),
        ("Jazz", 80),
    ]
    assert top([(name, amount) for name, amount in genre_revenue.items()]) == [
        ("Rock", Decimal("826.65")),
        ("Latin", Decimal("382.14")),
        ("Metal", Decimal("261.36")),
        ("Alternative & Punk", Decimal("241.56")),
        ("TV Shows", Decimal("93.53")),
    ]
    assert top(list(artist_revenue.items())) == [
        ("Iron Maiden", Decimal("138.60")),
        ("U2", Decimal("105.93")),
        ("Metallica", Decimal("90.09")),
        ("Led Zeppelin", Decimal("86.13")),
        ("Lost", Decimal("81.59")),
    ]
    assert top(list(country_revenue.items())) == [
        ("USA", Decimal("523.06")),
        ("Canada", Decimal("303.96")),
        ("France", Decimal("195.10")),
        ("Brazil", Decimal("190.10")),
        ("Germany", Decimal("156.48")),
    ]
    assert agent_revenue == {
        "Jane Peacock": Decimal("833.04"),
        "Margaret Park": Decimal("775.40"),
        "Steve Johnson": Decimal("720.16"),
    }
    iron_maiden_share = percent(Decimal("138.60"), revenue)
    assert iron_maiden_share == Decimal("5.95"), iron_maiden_share

    print("Headline numbers with no slicers applied")
    print(f"  Total revenue: {revenue}")
    print(f"  Orders: {orders}")
    print(f"  Tracks sold: {tracks_sold}")
    print(f"  Customers: {len(customer_ids)}")
    print(f"  Average order value (card format): {aov}")
    print(f"  Tracks per order (card format): {tracks_per_order}")
    print("Revenue by year, and year-over-year percent")
    for year in sorted(expected_years):
        yoy_text = "blank" if year == "2009" else str(yoy[year]) + "%"
        print(f"  {year}: orders {year_orders[year]}, revenue {year_revenue[year]}, YoY {yoy_text}")
    print(f"  2010-01 vs 2009-12: {months['2010-01']} vs {months['2009-12']}, MoM {mom_jan_2010}%")
    print(f"  Iron Maiden share of total revenue: {iron_maiden_share}%")


TABLE_RE = re.compile(r"^table (?:'([^']+)'|([A-Za-z_][\w ]*))\s*$")
COLUMN_RE = re.compile(r"^\tcolumn (?:'([^']+)'|([A-Za-z_][\w ]*))\s*$")
MEASURE_RE = re.compile(r"^\tmeasure (?:'([^']+)'|([A-Za-z_][\w %]*)) =")
SOURCE_RE = re.compile(r"^\t\tsourceColumn: (\w+)\s*$")
FILE_RE = re.compile(r'DataFolder & "([^"]+)"')
REL_RE = re.compile(
    r"^\t(?:fromColumn|toColumn): (?:'([^']+)'|([A-Za-z_][\w ]*))\.(?:'([^']+)'|([A-Za-z_][\w ]*))\s*$"
)
DAX_COLUMN_RE = re.compile(r"(?:'([^']+)'|([A-Za-z_][\w ]*))\[([^\]]+)\]")
DAX_MEASURE_RE = re.compile(r"(?<![\w'])\[([^\]]+)\]")


def _name(groups: tuple[str | None, ...], start: int) -> str:
    return groups[start] or groups[start + 1]


def load_model() -> tuple[dict[str, set[str]], dict[str, set[str]], dict[str, str]]:
    tables: dict[str, set[str]] = {}
    measures: dict[str, set[str]] = defaultdict(set)
    csv_for_table: dict[str, str] = {}
    current = None
    for path in (MODEL / "tables").glob("*.tmdl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            table_match = TABLE_RE.match(line)
            if table_match:
                current = table_match.group(1) or table_match.group(2)
                tables[current] = set()
                continue
            if current is None:
                continue
            column_match = COLUMN_RE.match(line)
            if column_match:
                tables[current].add(column_match.group(1) or column_match.group(2))
                continue
            measure_match = MEASURE_RE.match(line)
            if measure_match:
                measures[current].add(measure_match.group(1) or measure_match.group(2))
                continue
            file_match = FILE_RE.search(line)
            if file_match:
                csv_for_table[current] = file_match.group(1)
    return tables, measures, csv_for_table


def check_model() -> None:
    tables, measures, csv_for_table = load_model()
    all_measures = {name for names in measures.values() for name in names}
    errors: list[str] = []

    if set(tables) != {"Date", "Customer", "Track", "Sales Agent", "Sales"}:
        errors.append(f"unexpected tables: {sorted(tables)}")
    if len(all_measures) != 12:
        errors.append(f"expected 12 measures, found {sorted(all_measures)}")

    for path in (MODEL / "tables").glob("*.tmdl"):
        text = path.read_text(encoding="utf-8")
        current = None
        source_columns: list[str] = []
        for line in text.splitlines():
            table_match = TABLE_RE.match(line)
            if table_match:
                current = table_match.group(1) or table_match.group(2)
            source_match = SOURCE_RE.match(line)
            if source_match:
                source_columns.append(source_match.group(1))
            if not line.startswith("\tmeasure "):
                continue
            expression = line.split("=", 1)[1]
            for match in DAX_COLUMN_RE.finditer(expression):
                table = match.group(1) or match.group(2)
                column = match.group(3)
                if table not in tables or column not in tables[table]:
                    errors.append(f"{path.name}: missing column {table}[{column}]")
            stripped = DAX_COLUMN_RE.sub("", expression)
            for match in DAX_MEASURE_RE.finditer(stripped):
                measure_name = match.group(1)
                if measure_name not in all_measures:
                    errors.append(f"{path.name}: missing measure [{measure_name}]")
        if current is None:
            errors.append(f"{path.name}: no table")
            continue
        csv_name = csv_for_table.get(current)
        if csv_name is None:
            errors.append(f"{current}: no CSV partition")
            continue
        with (DATA / csv_name).open(encoding="utf-8", newline="") as handle:
            headers = next(csv.reader(handle))
        for source in source_columns:
            if source not in headers:
                errors.append(f"{current}: sourceColumn {source} is not in {csv_name}")

    relationship_lines = (MODEL / "relationships.tmdl").read_text(encoding="utf-8").splitlines()
    endpoints = [REL_RE.match(line).groups() for line in relationship_lines if REL_RE.match(line)]
    if len(endpoints) != 8:
        errors.append(f"expected 8 relationship endpoints, found {len(endpoints)}")
    for left_quoted, left_plain, right_quoted, right_plain in endpoints:
        table = left_quoted or left_plain
        column = right_quoted or right_plain
        if table not in tables or column not in tables[table]:
            errors.append(f"relationship column missing: {table}[{column}]")

    for visual_path in REPORT.glob("definition/pages/*/visuals/*/visual.json"):
        payload = json.loads(visual_path.read_text(encoding="utf-8"))
        if payload.get("name") != visual_path.parent.name:
            errors.append(f"{visual_path}: name does not match folder")
        schema = payload.get("$schema", "")
        if not schema.startswith("https://developer.microsoft.com/json-schemas/"):
            errors.append(f"{visual_path}: schema URL is not a Microsoft schema")
        _check_fields(payload, tables, all_measures, visual_path, errors)

    for json_path in REPORT.rglob("*.json"):
        json.loads(json_path.read_text(encoding="utf-8"))
        schema = json.loads(json_path.read_text(encoding="utf-8")).get("$schema", "")
        if schema and not schema.startswith("https://developer.microsoft.com/json-schemas/"):
            errors.append(f"{json_path}: unexpected schema URL")

    pages = json.loads((REPORT / "definition" / "pages" / "pages.json").read_text(encoding="utf-8"))
    for page_name in pages["pageOrder"]:
        page_path = REPORT / "definition" / "pages" / page_name / "page.json"
        if not page_path.exists():
            errors.append(f"missing page {page_name}")
        else:
            page = json.loads(page_path.read_text(encoding="utf-8"))
            if page["name"] != page_name:
                errors.append(f"{page_name}: page name mismatch")

    if errors:
        print("Model checks failed:", file=sys.stderr)
        for error in errors:
            print(f"  {error}", file=sys.stderr)
        sys.exit(1)
    print(f"Model references checked: {len(tables)} tables, {len(all_measures)} measures, report fields, CSV headers.")


def _check_fields(node, tables, measures, path: Path, errors: list[str]) -> None:
    if isinstance(node, dict):
        for kind in ("Column", "Measure"):
            if kind in node and isinstance(node[kind], dict):
                body = node[kind]
                entity = body.get("Expression", {}).get("SourceRef", {}).get("Entity")
                prop = body.get("Property")
                if not entity or not prop:
                    continue
                if kind == "Column" and (entity not in tables or prop not in tables[entity]):
                    errors.append(f"{path}: missing column {entity}[{prop}]")
                if kind == "Measure" and prop not in measures:
                    errors.append(f"{path}: missing measure {entity}[{prop}]")
        for value in node.values():
            _check_fields(value, tables, measures, path, errors)
    elif isinstance(node, list):
        for item in node:
            _check_fields(item, tables, measures, path, errors)


def main() -> None:
    check_numbers()
    check_model()
    print("All checks passed.")


if __name__ == "__main__":
    main()
