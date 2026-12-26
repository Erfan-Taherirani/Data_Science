"""Management-report charts for Erfan E-commerce.

Usage: python financial_report_charts.py [--monthly PATH] [--output-dir PATH]
Inputs: the project's verified monthly financial summary CSV.
Update the bridge constants if your final dataset has changed.
"""
from pathlib import Path
import argparse

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter, StrMethodFormatter
import numpy as np
import pandas as pd

NAVY = "#18334D"
POSITIVE = "#197A63"
NEGATIVE = "#B74740"
GREY = "#687888"
DEFAULT_MONTHLY = Path("Erfan_Ecommerce_Backup_2026-12-25/reports/monthly_financial_performance.csv")

REVENUE_DRIVERS = {
    "Order volume": 1846.16,
    "Cancellation rate": -4896.81,
    "Processing rate": -5214.71,
    "Return incidence": 1676.64,
    "AOV": 2412.96,
}
PROFIT_DRIVERS = {
    "Net revenue": -4175.75,
    "COGS": 309.95,
    "Modeled OpEx": 1816.45,
    "Shipping recovery": -2238.28,
    "Estimated tax": 900.40,
}


def save_chart(fig, path):
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def load_monthly(path):
    frame = pd.read_csv(path)
    frame["date"] = pd.to_datetime(frame["period"], format="%Y-%m")
    frame = frame.loc[frame["period_status"].str.casefold() == "complete"].copy()
    frame = frame.sort_values("date")
    frame["orders_per_day"] = frame["total_orders"] / frame["date"].dt.days_in_month
    frame["net_profit_margin_percent"] = 100 * frame["net_profit"] / frame["net_revenue"]
    return frame


def plot_trends(frame, output_dir):
    metrics = [
        ("net_revenue", "Net revenue", "$"),
        ("net_profit", "Estimated net profit", "$"),
        ("total_orders", "Orders placed", ""),
        ("net_profit_margin_percent", "Estimated net profit margin", "%"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.7), layout="constrained")
    for ax, (column, title, unit) in zip(axes.flat, metrics):
        ax.plot(frame["date"], frame[column], color=NAVY, lw=2, marker="o", ms=2.5)
        ax.set_title(title, loc="left", fontweight="bold")
        if unit == "$":
            ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"${x/1000:,.0f}k"))
        elif unit == "%":
            ax.yaxis.set_major_formatter(StrMethodFormatter("{x:.1f}%"))
        else:
            ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=4))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %y"))
        ax.grid(axis="y", alpha=.2)
        ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle("Monthly financial performance | Complete months only", fontweight="bold")
    save_chart(fig, output_dir / "01_monthly_financial_performance.png")


def plot_calendar_adjustment(frame, output_dir):
    fig, axes = plt.subplots(2, 1, figsize=(10, 5.6), sharex=True, layout="constrained")
    feb = frame["date"].dt.month.eq(2)
    for ax, col, title, fmt in [
        (axes[0], "total_orders", "Monthly placed orders", "{x:,.0f}"),
        (axes[1], "orders_per_day", "Placed orders per calendar day", "{x:.1f}"),
    ]:
        ax.plot(frame["date"], frame[col], color=NAVY, lw=1.8, marker="o", ms=3)
        ax.scatter(frame.loc[feb, "date"], frame.loc[feb, col], color=NEGATIVE,
                   s=48, zorder=3, label="February")
        ax.set_title(title, loc="left", fontweight="bold")
        ax.yaxis.set_major_formatter(StrMethodFormatter(fmt))
        ax.grid(axis="y", alpha=.2)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].legend(frameon=False, loc="upper right")
    axes[1].xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b %y"))
    fig.suptitle("Calendar adjustment: February's shorter reporting period", fontweight="bold")
    save_chart(fig, output_dir / "02_calendar_adjustment.png")


def plot_change_bridge(drivers, expected_change, title, filename, output_dir):
    names = list(drivers) + ["Net change"]
    values = np.asarray(list(drivers.values()), dtype=float)
    if not np.isclose(values.sum(), expected_change, atol=.02, rtol=0):
        raise ValueError(f"{title}: bridge does not reconcile to {expected_change}")
    starts = np.r_[0, np.cumsum(values)[:-1]]
    ends = starts + values
    fig, ax = plt.subplots(figsize=(11, 5.1), layout="constrained")
    for i, (start, end, value) in enumerate(zip(starts, ends, values)):
        ax.bar(i, abs(value), bottom=min(start, end), width=.62,
               color=POSITIVE if value >= 0 else NEGATIVE)
        ax.plot([i+.31, i+.69], [end, end], color=GREY, lw=.9, ls=":")
        high = max(start, end)
        ax.annotate(f"{value:+,.0f}", (i, high), xytext=(0, 5),
                    textcoords="offset points", ha="center", fontsize=9, fontweight="bold")
    total = values.sum()
    i = len(values)
    ax.bar(i, abs(total), bottom=min(0, total), width=.62, color=NAVY)
    ax.annotate(f"{total:+,.0f}", (i, max(0, total)), xytext=(0, 5),
                textcoords="offset points", ha="center", fontsize=10, fontweight="bold")
    ax.axhline(0, color=GREY, lw=1)
    ax.set_xticks(np.arange(len(names)), names, rotation=14, ha="right")
    ax.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax.set_ylabel("Cumulative change (USD)")
    ax.set_title(title, loc="left", fontweight="bold")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=.18)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(y=.18)
    save_chart(fig, output_dir / filename)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--monthly", type=Path, default=DEFAULT_MONTHLY)
    parser.add_argument("--output-dir", type=Path, default=Path("financial_report_figures"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.labelcolor": NAVY, "axes.titlecolor": NAVY})
    frame = load_monthly(args.monthly)
    plot_trends(frame, args.output_dir)
    plot_calendar_adjustment(frame, args.output_dir)
    plot_change_bridge(REVENUE_DRIVERS, -4175.75, "Net revenue change | 2024 to 2025",
                       "03_net_revenue_bridge.png", args.output_dir)
    plot_change_bridge(PROFIT_DRIVERS, -3387.23, "Estimated net profit change | 2024 to 2025",
                       "04_net_profit_bridge.png", args.output_dir)


if __name__ == "__main__":
    main()
