"""Reproduce the findings and charts in README.md.

Needs data/energy_dataset.csv (not in the repo: it ships with the course workbook).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
OUT = HERE / "charts"
REN = ["Wind", "Solar", "Hydropower and Pumped Storage"]
SOURCES = ["Coal", "Natural Gas", "Nuclear", "All Petroleum Products", *REN, "Other Fuel Sources"]
BLUE, ORANGE, GREY = "#2b6cb0", "#c05621", "#b8b5ae"

plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.dpi": 150, "savefig.bbox": "tight"})


def load():
    df = pd.read_csv(HERE / "data" / "energy_dataset.csv", low_memory=False)
    df["time"] = pd.to_datetime(df["Local Time at End of Hour"], format="%m/%d/%y %H:%M")
    return df


def save(fig, name):
    fig.savefig(OUT / name)
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    df = load()
    by = df.groupby("Region")[["Demand", "Net Generation", *REN]].sum()
    by["net"] = (by["Net Generation"] - by["Demand"]) / 1e6
    by["renewable_pct"] = by[REN].sum(axis=1) / by["Net Generation"] * 100

    s = by["net"].sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(s.index, s, color=[BLUE if v > 0 else ORANGE for v in s])
    ax.axvline(0, color="#333", lw=0.8)
    ax.set(title="Net production by region, 2022", xlabel="Generation minus demand (million MWh)")
    save(fig, "net_production.png")

    s = by["renewable_pct"].sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.barh(s.index, s, color=[BLUE if v >= s.nlargest(3).min() else GREY for v in s])
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set(title="Renewable share of generation, 2022 (top 3 highlighted)", xlabel="Percent of net generation")
    save(fig, "renewable_share.png")

    df["renewable"] = df[REN].sum(axis=1)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for region, color in (("NW", BLUE), ("CAL", ORANGE)):
        h = df[df.Region == region].groupby(df.time.dt.hour)["renewable"].sum() / 1e6
        ax.plot(h.index, h, color=color, lw=2.5)
        ax.text(23.3, h.iloc[-1], region, color=color, va="center", weight="bold")
        print(f"{region}: daily renewable max/min = {h.max() / h.min():.2f}x")
    ax.set(title="Renewable generation by hour of day, 2022", xlabel="Hour", ylabel="Million MWh (year total)", ylim=0)
    save(fig, "renewable_by_hour.png")

    nw = df[df.Region == "NW"]
    month = nw.groupby(nw.time.dt.to_period("M"))[["Demand", "Net Generation"]].sum().loc[:"2022-12"] / 1e6
    fig, ax = plt.subplots(figsize=(8, 4.5))
    x = [p.strftime("%b") for p in month.index]
    for col, color in (("Net Generation", BLUE), ("Demand", ORANGE)):
        ax.plot(x, month[col], color=color, lw=2.5, label=col)
    ax.set(title="Northwest supply and demand by month, 2022", ylabel="Million MWh", ylim=0)
    ax.legend(frameon=False, loc="lower left")
    save(fig, "nw_supply_demand.png")

    daily = df.groupby(["Region", df.time.dt.date])[["Demand", "Net Generation"]].sum().reset_index()
    daily = daily[daily.Demand > 0]
    cv = daily.groupby("Region")[["Demand", "Net Generation"]].agg(lambda v: v.std() / v.mean())
    print(by[["net", "renewable_pct"]].sort_values("net", ascending=False).round(1))
    print(cv.round(3).sort_values("Demand").head(4))
    print((nw[SOURCES].sum() / nw["Net Generation"].sum() * 100).round(1))


if __name__ == "__main__":
    main()
