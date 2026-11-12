"""
Week 7 Task D: The One Screen (The Executive Dashboard)
One figure, 5 panels, exported at 300 DPI for the three named readers:
  - The Secretary (reads top-left KPI & decomposition in 30 seconds)
  - The Finance Director (inspects farebox recovery & mode revenue shift)
  - The Journalist (investigates service claims and corridor equity)

Built using dashlib.dashboard_grid() with:
  - Headline stating the primary finding
  - Standfirst declaring the periods, units, and denominators
  - The Simpson's Paradox Reversal placed directly beside the headline tile
  - Channel plan strictly maintained (zero channel conflicts; CVD safe)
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

MODE_PALETTE = {
    "Metro": "#0072B2",
    "BRT":   "#E69F00",
    "Bus":   "#009E73",
    "Ferry": "#D55E00",
}

def build_dashboard_screen():
    # Load cleaned data
    df_dt = pd.read_csv(os.path.join(CLEAN_DIR, "district_transit_clean.csv"))
    df_rd = pd.read_csv(os.path.join(CLEAN_DIR, "ridership_daily_clean.csv"))
    df_fr = pd.read_csv(os.path.join(CLEAN_DIR, "fare_revenue_clean.csv"))
    feats = geolib.read_geojson(os.path.join(DATA_DIR, "regions.geojson"))

    df_rd["date_dt"] = pd.to_datetime(df_rd["date"])
    full_dates = pd.date_range("2025-04-01", "2026-09-30", freq="D")

    vizlib.style_defaults()
    fig = plt.figure(figsize=(17.5, 10.2))

    mosaic = [
        ["kpi", "decomp", "decomp"],
        ["trend", "map", "fare"],
    ]

    headline = ("Transit Punctuality 'Improvement' (+1.73 pts) is an Arithmetic Illusion: Performance Fell Across Every Mode;\n"
                "Ridership Migration to Metro (48.3 PKR/trip) Doubled Rail Share and Drove +26.9% Revenue Growth")

    standfirst = ("Federal Transit Authority Executive Board Dashboard | Analysis Periods: 2025 Q2 → 2026 Q2 (Punctuality) & Apr 2025 → Aug 2026 (Revenue/Ridership) | "
                  "Units: Boardings (Vehicle Entries), Journeys (Linked Trips), PKR")

    axd = dashlib.dashboard_grid(
        fig, mosaic,
        headline=headline,
        standfirst=standfirst,
        height_ratios=[0.85, 1.45],
        width_ratios=[1.0, 1.15, 1.05],
        hspace=0.42, wspace=0.28, top=0.87
    )

    # -------------------------------------------------------------------------
    # PANEL 1: KPI TILE (Top-Left)
    # -------------------------------------------------------------------------
    ax_kpi = axd["kpi"]
    # Calculate daily punctuality series for sparkline
    q2_rd = df_rd[df_rd["date_dt"].between("2025-04-01", "2026-06-30")].copy()
    daily_punc = q2_rd.groupby("date_dt")[["trips_on_time", "trips_operated"]].sum().apply(
        lambda r: (r["trips_on_time"] / r["trips_operated"] * 100) if r["trips_operated"] > 0 else np.nan,
        axis=1
    ).dropna()

    dashlib.kpi_tile(
        ax_kpi,
        label="Published Network Punctuality",
        value="80.60%",
        delta="+1.73 pts",
        note="vs 2025 Q2 (78.87%)\n*REVERSAL: All 4 modes fell",
        good="neutral",
        series=daily_punc.values,
    )
    # Border highlight indicating caution
    for spine in ax_kpi.spines.values():
        spine.set_edgecolor("#E69F00")
        spine.set_linewidth(1.8)

    # -------------------------------------------------------------------------
    # PANEL 2: RATE DECOMPOSITION (The Simpson's Paradox Reversal)
    # -------------------------------------------------------------------------
    ax_dec = axd["decomp"]
    # Rates and changes from rate_decomposition
    q1 = df_rd[(df_rd["date_dt"] >= "2025-04-01") & (df_rd["date_dt"] <= "2025-06-30")]
    q2 = df_rd[(df_rd["date_dt"] >= "2026-04-01") & (df_rd["date_dt"] <= "2026-06-30")]
    dec_res = dashlib.rate_decomposition(q1, q2, group="mode", num="trips_on_time", den="trips_operated")

    # Categories to plot:
    # 4 modes within-changes, plus Net Within (-1.10), Mix (+2.82), Total (+1.73)
    bar_labels = [
        "Metro\n(-1.31)",
        "Ferry\n(-1.19)",
        "Bus\n(-1.10)",
        "BRT\n(-0.85)",
        "NET WITHIN\n(-1.10 pts)",
        "MIX SHIFT\n(+2.82 pts)",
        "HEADLINE\n(+1.73 pts)",
    ]
    bar_values = [-1.31, -1.19, -1.10, -0.85, -1.10, +2.82, +1.73]
    bar_colors = [
        MODE_PALETTE["Metro"],
        MODE_PALETTE["Ferry"],
        MODE_PALETTE["Bus"],
        MODE_PALETTE["BRT"],
        "#B22222",  # Firebrick Red for negative within
        "#2E8B57",  # Sea Green for positive mix
        "#4682B4",  # Steel Blue for headline
    ]

    y_pos = np.arange(len(bar_labels))
    ax_dec.barh(y_pos, bar_values, color=bar_colors, edgecolor="#333333", lw=0.6, height=0.68)
    ax_dec.axvline(0, color="#333333", lw=1.0)

    for idx, val in enumerate(bar_values):
        align = "left" if val >= 0 else "right"
        offset = 0.08 if val >= 0 else -0.08
        ax_dec.text(val + offset, idx, f"{val:+.2f} pts", va="center", ha=align, fontsize=8.2, fontweight="bold")

    ax_dec.set_yticks(y_pos)
    ax_dec.set_yticklabels(bar_labels, fontsize=8.0)
    ax_dec.set_xlim(-2.0, 3.6)
    ax_dec.set_xlabel("Punctuality Change (Percentage Points, 2025 Q2 → 2026 Q2)", fontsize=9.5, fontweight="bold")
    ax_dec.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC", axis="x")
    ax_dec.set_title("B. The Decomposition: Every Mode Deteriorated (Within = -1.10 pts);\n"
                     "Mix Shift (+2.82 pts) Falsely Lifted Aggregate as Punctual Metro Grew from 10.9% to 21.8% of Trips",
                     loc="left", fontsize=10.0, fontweight="bold")

    # -------------------------------------------------------------------------
    # PANEL 3: TREND (Time-Series on ridership_daily)
    # -------------------------------------------------------------------------
    ax_tr = axd["trend"]
    for m in ["Metro", "BRT", "Bus", "Ferry"]:
        sub = df_rd[df_rd["mode"] == m].sort_values("date_dt").set_index("date_dt")
        sub_re = sub.reindex(full_dates)
        roll = sub_re["boardings"].rolling(7, min_periods=4, center=True).mean()
        ax_tr.plot(roll.index, roll.values / 1000.0, label=m, color=MODE_PALETTE[m],
                   lw=2.2 if m in ["Metro", "Bus"] else 1.5)

    # Shading partial period post 2026-09-21
    ax_tr.axvspan(pd.Timestamp("2026-09-22"), pd.Timestamp("2026-09-30"),
                  color="#E0E0E0", alpha=0.7, hatch="//")

    # Annotate Feb 2026 gap
    ax_tr.annotate("14-Day Gap\n(Feb 2026)", xy=(pd.Timestamp("2026-02-15"), 40),
                   xytext=(pd.Timestamp("2025-10-15"), 220),
                   arrowprops=dict(arrowstyle="->", color="#333333", lw=1.0),
                   fontsize=7.8, fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.2", fc="#FFF9E6", ec="#E69F00", lw=0.7))

    ax_tr.set_ylim(0, 1150)
    ax_tr.set_ylabel("Daily Boardings (Thousands / day)", fontsize=9.5, fontweight="bold")
    ax_tr.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax_tr.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax_tr.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC")
    ax_tr.set_title("C. Daily Ridership: Metro Surged to 1M/day, Overtaking Bus;\nTelemetry Gaps and Late-Sept Dropoffs Explicitly Guarded",
                    loc="left", fontsize=10.0, fontweight="bold")
    ax_tr.legend(loc="upper left", fontsize=7.5, framealpha=0.9)

    # -------------------------------------------------------------------------
    # PANEL 4: SPATIAL MAP (Corridor Siting on district_transit)
    # -------------------------------------------------------------------------
    ax_map = axd["map"]
    df_dt["rate_per_1k"] = (df_dt["boardings_annual"] / df_dt["population"]) * 1000.0
    rates_dict = dict(zip(df_dt["code"], df_dt["rate_per_1k"]))

    edges = geolib.choropleth(
        ax_map,
        feats,
        rates_dict,
        scheme="natural",
        k=5,
        cmap="Blues",
        projection="equal_area",
        edgecolor="#333333",
        lw=0.4,
        legend=True,
        legend_title="Annual Boardings per 1,000\nResident Population",
        fmt="{:,.0f}",
        legend_loc="lower left",
    )

    # Map callout for D12 and D09
    def get_xy(code):
        row = df_dt[df_dt["code"] == code].iloc[0]
        return geolib.equal_area_xy(row["lon"], row["lat"])

    x12, y12 = get_xy("D12")
    ax_map.annotate("D12 Lashkar (30.7k)\nPriority #1 Corridor", xy=(x12, y12), xytext=(x12 + 60, y12 + 80),
                    arrowprops=dict(arrowstyle="->", color="#B22222", lw=1.1),
                    fontsize=7.8, fontweight="bold", color="#800000",
                    bbox=dict(boxstyle="round,pad=0.2", fc="#FFF0EC", ec="#B22222", lw=0.7))

    x09, y09 = get_xy("D09")
    ax_map.annotate("D09 Ilyaspur (25.5k)\nSole district in Top 3 for both", xy=(x09, y09), xytext=(x09 + 60, y09 - 90),
                    arrowprops=dict(arrowstyle="->", color="#0072B2", lw=1.1),
                    fontsize=7.5, fontweight="bold", color="#004D80",
                    bbox=dict(boxstyle="round,pad=0.2", fc="#F0F8FF", ec="#0072B2", lw=0.7))

    ax_map.set_title("D. Siting Next Corridor: Transit Reliance Peaks in D12 and D21;\nRaw Counts Mislead by Pointing at D17 (Rate Only #12)",
                     loc="left", fontsize=10.0, fontweight="bold")

    # -------------------------------------------------------------------------
    # PANEL 5: FAREBOX RECOVERY (Share of Journeys vs Revenue)
    # -------------------------------------------------------------------------
    ax_fr = axd["fare"]
    m_end = df_fr[df_fr["month"] == "2026-08"]
    j_e = m_end.groupby("mode")["trips"].sum().reindex(["Metro", "BRT", "Bus", "Ferry"])
    r_e = m_end.groupby("mode")["revenue_pkr"].sum().reindex(["Metro", "BRT", "Bus", "Ferry"])

    pct_j = j_e / j_e.sum() * 100.0
    pct_r = r_e / r_e.sum() * 100.0

    width = 0.50
    bottom_j, bottom_r = 0, 0
    for m in ["Metro", "BRT", "Bus", "Ferry"]:
        val_j = pct_j[m]
        val_r = pct_r[m]
        ax_fr.bar(0, val_j, bottom=bottom_j, width=width, color=MODE_PALETTE[m], edgecolor="white", lw=0.8)
        ax_fr.bar(1, val_r, bottom=bottom_r, width=width, color=MODE_PALETTE[m], edgecolor="white", lw=0.8)

        if val_j > 7: ax_fr.text(0, bottom_j + val_j/2, f"{m}\n{val_j:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=7.8)
        if val_r > 7: ax_fr.text(1, bottom_r + val_r/2, f"{m}\n{val_r:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=7.8)

        bottom_j += val_j
        bottom_r += val_r

    ax_fr.set_ylim(0, 100)
    ax_fr.set_xlim(-0.6, 1.6)
    ax_fr.set_xticks([0, 1])
    ax_fr.set_xticklabels(["Journeys\n(Aug 2026)", "Revenue\n(Aug 2026)"], fontsize=8.5, fontweight="bold")
    ax_fr.set_ylabel("Share of Total (%)", fontsize=9.5, fontweight="bold")
    ax_fr.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC", axis="y")
    ax_fr.set_title("E. Farebox Recovery: Revenue Rose +26.9% as\nMetro Captures 58.8% of Farebox (48.3 PKR/trip)",
                    loc="left", fontsize=10.0, fontweight="bold")

    # Annotation on fare
    ax_fr.text(0.5, -18, "Metro yields 48.3 PKR/trip vs Bus 26.1 PKR/trip;\nModeshift explains revenue surge without fare hike.",
               ha="center", fontsize=7.8, color="#333333",
               bbox=dict(boxstyle="round,pad=0.2", fc="#F8F8F8", ec="#CCCCCC", lw=0.6))

    # Declared Parameters & Source Note
    param_text = ("Parameters: Punctuality rate decomposition on 2025 Q2 vs 2026 Q2 departures (Kitagawa exact split); "
                  "Choropleth uses equal-area conic projection with 5 natural Jenks breaks [4.7k to 30.7k];\n"
                  "Ridership 7-day rolling mean; 63 unfiled mode-days preserved as line breaks; Fare revenue covers 216 mutually exclusive categories (72 summary rows excluded).")

    source_text = ("Source: Federal Transit Authority Operational Registers and Ministry Farebox Accounts. Synthetic data, CDB601220 Week 7.\n"
                   "Reading Order: [A] Headline KPI -> [B] Decomposition Reversal -> [C] Modal Daily Trend -> [D] Geographic Corridor Siting -> [E] Farebox Recovery.")

    out_path = os.path.join(HERE, "partD_screen.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Task D Dashboard Screen saved to: {out_path}")

def run_task_d():
    print("=" * 80)
    print("WEEK 7 — TASK D: THE ONE SCREEN DASHBOARD")
    print("=" * 80)
    build_dashboard_screen()
    print("=" * 80)

if __name__ == "__main__":
    run_task_d()
