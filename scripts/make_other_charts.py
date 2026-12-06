"""Charts for Fortune 500 and Climate Conference. Every value below is copied from the verified project results
(stated in each project README); the source datasets were built in DB Fiddle and are not stored in this repo."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

NAVY, TEAL, GRAY, SAND = "#1F3A5F", "#2A9D8F", "#6B7280", "#E9C46A"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})

def bar(path, title, labels, vals, xlabel, ylabel, fmt, source, colors=None, horizontal=False):
    fig, ax = plt.subplots(figsize=(8, 4.667), dpi=150)
    colors = colors or [TEAL] * len(vals)
    if horizontal:
        labels, vals, colors = labels[::-1], vals[::-1], colors[::-1]
        bars = ax.barh(labels, vals, color=colors)
        ax.set_xlabel(xlabel, color=GRAY); ax.set_ylabel(ylabel, color=GRAY)
        ax.set_xlim(0, max(vals) * 1.15)
        for b, v in zip(bars, vals):
            ax.text(v + max(vals) * 0.01, b.get_y() + b.get_height() / 2, fmt.format(v), va="center", fontsize=10, color=NAVY)
    else:
        bars = ax.bar(labels, vals, color=colors, width=0.6)
        ax.set_xlabel(xlabel, color=GRAY); ax.set_ylabel(ylabel, color=GRAY)
        ax.set_ylim(0, max(vals) * 1.15)
        if fmt == "{:.0f}": ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + max(vals) * 0.01, fmt.format(v), ha="center", fontsize=11, color=NAVY)
    ax.set_title(title, fontsize=15, fontweight="bold", color=NAVY, loc="left")
    ax.text(0, -0.2, source, transform=ax.transAxes, fontsize=8, color=GRAY)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)

F = "fortune-500-analysis/assets/"
bar(F + "fortune500_pto_categories.png", "Companies by paid time off category (43 companies)",
    ["Excellent PTO\n(22+ days)", "Good PTO\n(17 to 21 days)", "Limited PTO\n(12 to 16 days)"], [9, 18, 16],
    "PTO category", "Number of companies", "{:.0f}", "Source: Fortune 500 workplace table, project query 3", [TEAL, SAND, GRAY])
bar(F + "fortune500_industry_revenue.png", "Total revenue by industry, top 3 (Retail excluded)",
    ["Technology", "Manufacturing", "Energy"], [2535.26, 2151.4, 1616.61],
    "Total revenue", "Industry", "{:,.2f}", "Source: Fortune 500 workplace table, project query 5", None, True)
bar(F + "fortune500_industry_tenure.png", "Industries averaging more than 6 years of employee tenure",
    ["Financials", "Energy", "Manufacturing"], [6.9, 6.87, 6.68],
    "Average employee tenure (years)", "Industry", "{:.2f}", "Source: Fortune 500 workplace table, project query 4", None, True)

C = "climate-conference-analysis/assets/"
bar(C + "climate_vips_by_association.png", "VIPs by association type (30 VIPs)",
    ["Education", "Government", "Research", "Private"], [11, 10, 5, 4],
    "Association type", "Number of VIPs", "{:.0f}", "Source: Climate Conference database, project query 5")
bar(C + "climate_hotel_reservations.png", "VIPs with a reservation, by hotel (27 VIPs)",
    ["Marriott", "Hyatt Downtown", "Four Season's"], [11, 9, 7],
    "Hotel", "Number of VIPs", "{:.0f}", "Source: Climate Conference database, project query 2")
