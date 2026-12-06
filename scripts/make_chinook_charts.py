"""Regenerates the Chinook charts from chinook.db. Usage (run from the repo root): python scripts/make_chinook_charts.py path/to/chinook.db"""
import sqlite3, sys, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DB = sys.argv[1] if len(sys.argv) > 1 else "chinook.db"
OUT = "chinook-music-store-analysis/assets/"
NAVY, TEAL, GRAY = "#1F3A5F", "#2A9D8F", "#6B7280"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})

c = sqlite3.connect(DB)
Q = {
 "agents": ("Total sales by sales agent (all years)", "Total sales", """SELECT e.FirstName || ' ' || e.LastName, ROUND(SUM(i.Total),2) FROM employees e JOIN customers c ON c.SupportRepId=e.EmployeeId JOIN invoices i ON i.CustomerId=c.CustomerId GROUP BY e.EmployeeId ORDER BY 2 DESC""", "chinook_sales_by_agent.png"),
 "genres": ("Top 5 genres by tracks sold", "Tracks sold", """SELECT g.Name, COUNT(*) FROM invoice_items ii JOIN tracks t ON ii.TrackId=t.TrackId JOIN genres g ON t.GenreId=g.GenreId GROUP BY g.Name ORDER BY 2 DESC LIMIT 5""", "chinook_top_genres.png"),
 "countries": ("Top 5 countries by revenue", "Revenue", """SELECT c.Country, ROUND(SUM(i.Total),2) FROM invoices i JOIN customers c ON i.CustomerId=c.CustomerId GROUP BY c.Country ORDER BY 2 DESC LIMIT 5""", "chinook_top_countries.png"),
 "artists": ("Top 5 artists by revenue", "Revenue", """SELECT ar.Name, ROUND(SUM(ii.UnitPrice*ii.Quantity),2) FROM invoice_items ii JOIN tracks t ON ii.TrackId=t.TrackId JOIN albums al ON t.AlbumId=al.AlbumId JOIN artists ar ON al.ArtistId=ar.ArtistId GROUP BY ar.ArtistId ORDER BY 2 DESC LIMIT 5""", "chinook_top_artists.png"),
}
data = {}
for k, (title, xl, sql, fn) in Q.items():
    rows = c.execute(sql).fetchall()
    data[k] = rows
    labels, vals = [r[0] for r in rows][::-1], [r[1] for r in rows][::-1]
    fig, ax = plt.subplots(figsize=(8, 4.667), dpi=150)  # 1200x700
    colors = [GRAY] * (len(vals) - 1) + [TEAL]
    bars = ax.barh(labels, vals, color=colors)
    ax.set_title(title, fontsize=15, fontweight="bold", color=NAVY, loc="left")
    ax.set_xlabel(xl, color=GRAY); ax.set_ylabel({"agents":"Sales agent","genres":"Genre","countries":"Country","artists":"Artist"}[k], color=GRAY)
    fmt = "{:,.0f}" if k == "genres" else "{:,.2f}"
    for b, v in zip(bars, vals):
        ax.text(v + max(vals) * 0.01, b.get_y() + b.get_height() / 2, fmt.format(v), va="center", fontsize=10, color=NAVY)
    ax.set_xlim(0, max(vals) * 1.15)
    ax.text(0, -0.2, "Source: Chinook database (SQLite)", transform=ax.transAxes, fontsize=8, color=GRAY)
    fig.tight_layout(); fig.savefig(OUT + fn); plt.close(fig)
print(json.dumps(data, indent=1))
