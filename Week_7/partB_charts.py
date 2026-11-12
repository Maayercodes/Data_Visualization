"""
Week 7 Task B: The Static Spine (Four Charts, Four Questions)
Answering four distinct question types from Week 1:
  - Chart B1: Trend (Time-Series on ridership_daily_clean.csv)
  - Chart B2: Composition (Part-to-Whole on fare_revenue_clean.csv)
  - Chart B3: Spatial Comparison (Normalized Choropleth on district_transit_clean.csv)
  - Chart B4: Relationship (Scatter plot with subsidy analysis on routes_clean.csv)

Strict craft adherence:
  - Finding stated in title
  - Zero baseline on axes where applicable, no second y-axis
  - Colour with semantic meaning (CVD-safe)
  - Selective direct labelling
  - Source note & declared parameters on every figure
  - 300 DPI export
"""
from __future__ import annotations

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd

import dashlib
import geolib
import vizlib

HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN_DIR = os.path.join(HERE, "clean")
DATA_DIR = os.path.join(HERE, "data")

# Shared semantic mode palette (CVD safe)
MODE_PALETTE = {
    "Metro": "#0072B2",  # Rail Blue
    "BRT":   "#E69F00",  # Bus Rapid Transit Amber
    "Bus":   "#009E73",  # Local Bus Teal
    "Ferry": "#D55E00",  # Maritime Vermilion
}

# -----------------------------------------------------------------------------
# CHART B1: TREND (Time-Series on ridership_daily_clean.csv)
# -----------------------------------------------------------------------------
def build_chart_b1():
    df = pd.read_csv(os.path.join(CLEAN_DIR, "ridership_daily_clean.csv"))
    df["date_dt"] = pd.to_datetime(df["date"])

    full_dates = pd.date_range("2025-04-01", "2026-09-30", freq="D")
    modes = ["Metro", "BRT", "Bus", "Ferry"]

    vizlib.style_defaults()
    fig, ax = plt.subplots(figsize=(11.0, 6.2))

    for m in modes:
        sub = df[df["mode"] == m].sort_values("date_dt").set_index("date_dt")
        sub_re = sub.reindex(full_dates)
        # 7-day rolling mean
        roll = sub_re["boardings"].rolling(7, min_periods=4, center=True).mean()
        ax.plot(roll.index, roll.values / 1000.0, label=m, color=MODE_PALETTE[m],
                linewidth=2.4 if m in ["Metro", "Bus"] else 1.8)

    # Shading partial final period post 2026-09-21
    ax.axvspan(pd.Timestamp("2026-09-22"), pd.Timestamp("2026-09-30"),
               color="#EEEEEE", alpha=0.8, hatch="//",
               label="Partial Reporting Period\n(Bus & Ferry unfiled)")

    # Annotate 14-day Metro gap
    ax.annotate("14-Day Metro Telemetry Outage\n(2026-02-09 to 2026-02-22:\npreserved as gap, not zero)",
                xy=(pd.Timestamp("2026-02-15"), 50),
                xytext=(pd.Timestamp("2025-11-01"), 220),
                arrowprops=dict(arrowstyle="->", color="#333333", lw=1.1),
                fontsize=8.5, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.3", fc="#FFF9E6", ec="#E69F00", lw=0.8))

    # Annotate Metro overtaking Bus
    ax.annotate("Modeshift Inflection Point:\nMetro (+99.5%) overtakes Bus\nas primary transit backbone",
                xy=(pd.Timestamp("2026-03-01"), 680),
                xytext=(pd.Timestamp("2025-07-01"), 900),
                arrowprops=dict(arrowstyle="->", color="#0072B2", lw=1.2),
                fontsize=9.0, fontweight="bold", color="#004D80",
                bbox=dict(boxstyle="round,pad=0.3", fc="#F0F8FF", ec="#0072B2", lw=1.0))

    ax.set_ylim(0, 1150)
    ax.set_ylabel("Daily Boardings (Thousands / day)", fontsize=11, fontweight="bold")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC")

    ax.set_title("Metro Ridership Doubled (+99.5%) to Overtake Bus as Federation Backbone by Early 2026;\n"
                 "Data Audit Exposes 14-Day SCADA Blackout in February and Unfiled September Returns",
                 loc="left", fontsize=12.5, fontweight="bold", pad=12)

    ax.legend(loc="upper left", framealpha=0.92, fontsize=8.5)

    param_text = ("Parameters: 7-day centered rolling mean; 63 unfiled mode-days shown as gap breaks; "
                  "30 duplicate May Bus returns removed; partial period post 2026-09-21 shaded;\n"
                  "Reporting span: 2025-04-01 to 2026-09-30 (548 calendar days); unit = vehicle boardings.")
    
    source_text = ("Source: Federal Transit Authority daily operational telemetry (ridership_daily.csv). Synthetic data, CDB601220 Week 7.\n"
                   "Decision Supported: Evaluates fleet re-allocation from declining bus corridors to over-capacity metro trunk lines.")

    out_path = os.path.join(HERE, "partB_1.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Chart B1 (Trend) saved to: {out_path}")


# -----------------------------------------------------------------------------
# CHART B2: COMPOSITION / HIERARCHY (Part-to-Whole on fare_revenue_clean.csv)
# -----------------------------------------------------------------------------
def build_chart_b2():
    df = pd.read_csv(os.path.join(CLEAN_DIR, "fare_revenue_clean.csv"))

    # Compare complete start month (2025-04) vs end month (2026-08)
    m_start = df[df["month"] == "2025-04"]
    m_end = df[df["month"] == "2026-08"]

    modes = ["Metro", "BRT", "Bus", "Ferry"]

    j_s = m_start.groupby("mode")["trips"].sum().reindex(modes)
    j_e = m_end.groupby("mode")["trips"].sum().reindex(modes)
    r_s = m_start.groupby("mode")["revenue_pkr"].sum().reindex(modes)
    r_e = m_end.groupby("mode")["revenue_pkr"].sum().reindex(modes)

    pct_j_s = j_s / j_s.sum() * 100.0
    pct_j_e = j_e / j_e.sum() * 100.0
    pct_r_s = r_s / r_s.sum() * 100.0
    pct_r_e = r_e / r_e.sum() * 100.0

    vizlib.style_defaults()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 6.2), gridspec_kw={"wspace": 0.25})

    x_bars = [0, 1]
    width = 0.55

    # Left plot: Journeys share
    bottom_s, bottom_e = 0, 0
    for m in modes:
        val_s = pct_j_s[m]
        val_e = pct_j_e[m]
        ax1.bar(0, val_s, bottom=bottom_s, width=width, color=MODE_PALETTE[m], label=m, edgecolor="white", lw=1)
        ax1.bar(1, val_e, bottom=bottom_e, width=width, color=MODE_PALETTE[m], edgecolor="white", lw=1)

        # Direct labels on stacks
        if val_s > 8: ax1.text(0, bottom_s + val_s/2, f"{m}\n{val_s:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
        if val_e > 8: ax1.text(1, bottom_e + val_e/2, f"{m}\n{val_e:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)

        bottom_s += val_s
        bottom_e += val_e

    ax1.set_ylim(0, 100)
    ax1.set_xlim(-0.6, 1.6)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["Apr 2025\n(48.8M Journeys)", "Aug 2026\n(54.7M Journeys, +12.1%)"], fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Share of Transfer-Linked Journeys (%)", fontsize=10.5, fontweight="bold")
    ax1.set_title("A. Journey Volume Composition Shift\nMetro expanded from 27.8% to 49.4% share", loc="left", fontsize=10.5, fontweight="bold")
    ax1.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC", axis="y")

    # Right plot: Revenue share
    bottom_rs, bottom_re = 0, 0
    for m in modes:
        val_rs = pct_r_s[m]
        val_re = pct_r_e[m]
        ax2.bar(0, val_rs, bottom=bottom_rs, width=width, color=MODE_PALETTE[m], edgecolor="white", lw=1)
        ax2.bar(1, val_re, bottom=bottom_re, width=width, color=MODE_PALETTE[m], edgecolor="white", lw=1)

        if val_rs > 8: ax2.text(0, bottom_rs + val_rs/2, f"{m}\n{val_rs:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
        if val_re > 8: ax2.text(1, bottom_re + val_re/2, f"{m}\n{val_re:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)

        bottom_rs += val_rs
        bottom_re += val_re

    ax2.set_ylim(0, 100)
    ax2.set_xlim(-0.6, 1.6)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(["Apr 2025\n(1.85B PKR)", "Aug 2026\n(2.35B PKR, +26.9%)"], fontsize=9.5, fontweight="bold")
    ax2.set_ylabel("Share of Commercial Fare Revenue (%)", fontsize=10.5, fontweight="bold")
    ax2.set_title("B. Farebox Revenue Composition Shift\nMetro captures 58.8% of revenue (48.3 PKR/trip)", loc="left", fontsize=10.5, fontweight="bold")
    ax2.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC", axis="y")

    fig.suptitle("Fare Revenue Rose +26.9% While Journeys Grew Only +12.1%: Revenue Surge is Driven by\n"
                 "Passenger Modeshift to High-Yield Metro (48.3 PKR/trip) at the Expense of Subsidized Bus (26.1 PKR/trip)",
                 fontsize=12.0, fontweight="bold", y=0.98)

    param_text = ("Parameters: Mutually exclusive 216 fare categories (72 'All tickets' rows excluded); complete comparison 2025-04 vs 2026-08;\n"
                  "August 2026 Journey shares: Metro 49.4%, BRT 24.9%, Bus 23.5%, Ferry 2.2% | Revenue shares: Metro 58.8%, BRT 22.9%, Bus 14.8%, Ferry 3.4%.")
    
    source_text = ("Source: Ministry of Transport Farebox Returns (fare_revenue.csv). Synthetic data, CDB601220 Week 7.\n"
                   "Decision Supported: Confirms to the Finance Director that revenue growth reflects rider migration to rail rather than fare elasticity.")

    out_path = os.path.join(HERE, "partB_2.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Chart B2 (Composition) saved to: {out_path}")


# -----------------------------------------------------------------------------
# CHART B3: NORMALIZED SPATIAL MAP (on district_transit_clean.csv)
# -----------------------------------------------------------------------------
def build_chart_b3():
    df = pd.read_csv(os.path.join(CLEAN_DIR, "district_transit_clean.csv"))
    feats = geolib.read_geojson(os.path.join(DATA_DIR, "regions.geojson"))

    df["rate_per_1k"] = (df["boardings_annual"] / df["population"]) * 1000.0
    rates_dict = dict(zip(df["code"], df["rate_per_1k"]))

    vizlib.style_defaults()
    fig, ax = plt.subplots(figsize=(8.0, 7.2))

    edges = geolib.choropleth(
        ax,
        feats,
        rates_dict,
        scheme="natural",
        k=5,
        cmap="Blues",
        projection="equal_area",
        edgecolor="#333333",
        lw=0.5,
        legend=True,
        legend_title="Annual Boardings per 1,000\nResident Population",
        fmt="{:,.0f}",
        legend_loc="lower left",
    )

    # Annotate top 3 rate districts
    def get_xy(code):
        row = df[df["code"] == code].iloc[0]
        return geolib.equal_area_xy(row["lon"], row["lat"])

    x12, y12 = get_xy("D12")
    ax.annotate("D12 Lashkar\n(30,655 / 1k pop, Rank #1)", xy=(x12, y12), xytext=(x12 + 60, y12 + 90),
                arrowprops=dict(arrowstyle="->", color="#B22222", lw=1.2),
                fontsize=8.5, fontweight="bold", color="#800000",
                bbox=dict(boxstyle="round,pad=0.2", fc="#FFF0EC", ec="#B22222", lw=0.8))

    x21, y21 = get_xy("D21")
    ax.annotate("D21 Ushkan\n(28,101 / 1k pop, Rank #2)", xy=(x21, y21), xytext=(x21 - 180, y21 + 50),
                arrowprops=dict(arrowstyle="->", color="#333333", lw=1.0),
                fontsize=8.5, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", fc="#FFFFFF", ec="#666666", lw=0.8))

    x09, y09 = get_xy("D09")
    ax.annotate("D09 Ilyaspur\n(25,546 / 1k pop, Rank #3;\nSole district in Top-3 for both)", xy=(x09, y09), xytext=(x09 + 60, y09 - 100),
                arrowprops=dict(arrowstyle="->", color="#0072B2", lw=1.2),
                fontsize=8.5, fontweight="bold", color="#004D80",
                bbox=dict(boxstyle="round,pad=0.2", fc="#F0F8FF", ec="#0072B2", lw=0.8))

    ax.set_title("Per-Capita Public Transit Reliance Peaks in Peripheral Districts D12 (Lashkar) and D21 (Ushkan);\n"
                 "Raw Boardings Mislead by Pointing at D17 (Qilabad), Whose Rate (16.2k) Ranks Only 12th",
                 loc="left", fontsize=11.5, fontweight="bold", pad=12)

    param_text = ("Parameters: Normalized metric = (Annual Boardings / Population) × 1,000; D00 dropped; D05/D15/D23 boardings scaled by 1,000;\n"
                  "Equal-area projection; 5 Jenks natural break classes: [4,683, 10,001, 14,229, 18,454, 25,546, 30,655]; national pooled rate = 15,099.")
    
    source_text = ("Source: Federal Transit Authority Asset Register (district_transit.csv). Synthetic data, CDB601220 Week 7.\n"
                   "Decision Supported: Guides the Board's corridor expansion budget to districts with severe transit reliance rather than city size.")

    out_path = os.path.join(HERE, "partB_3.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Chart B3 (Spatial Map) saved to: {out_path}")


# -----------------------------------------------------------------------------
# CHART B4: RELATIONSHIP (Scatter on routes_clean.csv)
# -----------------------------------------------------------------------------
def build_chart_b4():
    df = pd.read_csv(os.path.join(CLEAN_DIR, "routes_clean.csv"))
    valid = df.dropna(subset=["cost_recovery_pct", "subsidy_pkr_per_trip"]).copy()

    vizlib.style_defaults()
    fig, ax = plt.subplots(figsize=(10.5, 6.2))

    for m in ["Metro", "BRT", "Bus", "Ferry"]:
        sub = valid[valid["mode"] == m]
        ax.scatter(sub["cost_recovery_pct"], sub["subsidy_pkr_per_trip"],
                   color=MODE_PALETTE[m], label=m,
                   s=sub["boardings_annual"] / 300000.0, alpha=0.85,
                   edgecolors="#222222", linewidth=0.8)

    # Highlight interesting outliers
    r002 = valid[valid["route_id"] == "R002"].iloc[0]
    ax.annotate(f"R002 Metro (C2)\n66.3% Recovery, 22.9 PKR Subsidy\n(Highest commercial recovery)",
                xy=(r002["cost_recovery_pct"], r002["subsidy_pkr_per_trip"]),
                xytext=(r002["cost_recovery_pct"] - 14, r002["subsidy_pkr_per_trip"] - 8),
                arrowprops=dict(arrowstyle="->", color="#0072B2", lw=1.1),
                fontsize=8.5, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", fc="#F0F8FF", ec="#0072B2", lw=0.8))

    r036 = valid[valid["route_id"] == "R036"].iloc[0]
    ax.annotate(f"R036 Ferry (C6)\n18.0% Recovery, 50.9 PKR Subsidy\n(Highest per-trip subsidy)",
                xy=(r036["cost_recovery_pct"], r036["subsidy_pkr_per_trip"]),
                xytext=(r036["cost_recovery_pct"] + 4, r036["subsidy_pkr_per_trip"] - 4),
                arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.1),
                fontsize=8.5, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", fc="#FFF0EC", ec="#D55E00", lw=0.8))

    ax.set_xlim(0, 75)
    ax.set_ylim(10, 56)
    ax.set_xlabel("Operating Cost Recovery (%)", fontsize=11, fontweight="bold")
    ax.set_ylabel("Public Subsidy Required (PKR per Journey)", fontsize=11, fontweight="bold")
    ax.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC")

    ax.set_title("Operating Cost Recovery Ranges 4x Across Transit Modes (14% to 66%);\n"
                 "Maritime Ferry Corridors Require up to 51 PKR/trip in Public Subsidies Despite Low Ridership",
                 loc="left", fontsize=12.5, fontweight="bold", pad=12)

    ax.legend(loc="upper right", framealpha=0.92, fontsize=8.5, title="Transit Mode (Bubble size = Annual Boardings)")

    param_text = ("Parameters: 34 usable routes (2 coded 0.0% cost recovery records converted to NaN);\n"
                  "Bubble area proportional to annual route boardings; axes start at logical baselines; unit = % recovery and PKR/journey.")
    
    source_text = ("Source: Federal Transit Authority Route Register (routes.csv). Synthetic data, CDB601220 Week 7.\n"
                   "Decision Supported: Identifies deeply subsidized ferry and rural bus feeder routes for tariff and service restructuring.")

    out_path = os.path.join(HERE, "partB_4.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Chart B4 (Relationship) saved to: {out_path}")


def run_task_b():
    print("=" * 80)
    print("WEEK 7 — TASK B: GENERATING FOUR DIVERSE STATIC CHARTS")
    print("=" * 80)
    build_chart_b1()
    build_chart_b2()
    build_chart_b3()
    build_chart_b4()
    print("=" * 80)
    print("All four Task B charts generated successfully at 300 DPI.")
    print("=" * 80)

if __name__ == "__main__":
    run_task_b()

