"""
Week 6 Task C: The Figure the Board Will Actually See
One figure, one message, for one named reader, answering the board's first question:
  "Where is supply least reliable? Not where are there most interruptions — where is service worst."

Linked Presentation:
  - Left Panel: Equal-area projected choropleth of Interruptions per 1,000 Households
    (5-class Jenks natural breaks, sequential single-hue palette, darker means worse).
  - Right Panel: Aligned sorted bar chart of all 24 districts by outage rate per 1,000 households,
    with national pooled benchmark (43.7) and highlighting the counterfactual trap:
    raw counts point at large cities (D17, D24) whose rates are below average,
    while obscuring worst-hit rural feeders (D12, D11). Only D13 Mehrabad is in both.
"""
from __future__ import annotations

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import geolib
import vizlib

HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN_DIR = os.path.join(HERE, "clean")
DATA_DIR = os.path.join(HERE, "data")

def build_board_figure():
    dist_path = os.path.join(CLEAN_DIR, "district_grid_clean.csv")
    geojson_path = os.path.join(DATA_DIR, "regions.geojson")

    df = pd.read_csv(dist_path)
    feats = geolib.read_geojson(geojson_path)

    # Compute normalized metric: Interruptions per 1,000 billed domestic households
    df["rate_per_1k_hh"] = (df["outages"] / df["households"]) * 1000.0
    rates_dict = dict(zip(df["code"], df["rate_per_1k_hh"]))

    # Sort districts ascending for horizontal bar chart (worst at top)
    df_sorted = df.sort_values("rate_per_1k_hh", ascending=True).reset_index(drop=True)

    national_pooled_rate = (df["outages"].sum() / df["households"].sum()) * 1000.0  # 43.65 -> 43.7

    vizlib.style_defaults()
    fig, (ax_map, ax_bar) = plt.subplots(1, 2, figsize=(15.0, 7.8),
                                         gridspec_kw={"width_ratios": [1.05, 1.25], "wspace": 0.28})

    # -------------------------------------------------------------------------
    # LEFT PANEL: Equal-Area Projected Choropleth Map
    # -------------------------------------------------------------------------
    edges = geolib.choropleth(
        ax_map,
        feats,
        rates_dict,
        scheme="natural",
        k=5,
        cmap="PuBu",  # Sequential light-to-dark blue/purple, CVD safe
        projection="equal_area",
        edgecolor="#333333",
        lw=0.6,
        legend=True,
        legend_title="Interruptions per 1,000\nBilled Households (Annual)",
        fmt="{:.1f}",
        legend_loc="lower left",
    )
    ax_map.set_title("A. Geographic Distribution of Failure Rate\nEqual-area projection (natural Jenks breaks)",
                     loc="left", fontsize=11, fontweight="bold", pad=8)

    # Annotate top crisis districts on map
    # Coordinates from district_grid (lon, lat projected via geolib.equal_area_xy)
    def get_xy(code):
        row = df[df["code"] == code].iloc[0]
        return geolib.equal_area_xy(row["lon"], row["lat"])

    x13, y13 = get_xy("D13")
    ax_map.annotate("D13 Mehrabad\n(Worst crisis)", xy=(x13, y13), xytext=(x13 - 180, y13 - 120),
                    arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.2),
                    fontsize=8.5, fontweight="bold", color="#801000",
                    bbox=dict(boxstyle="round,pad=0.2", fc="#FFF0EC", ec="#D55E00", lw=0.8))

    x12, y12 = get_xy("D12")
    ax_map.annotate("D12 Lashkar\n(50.9/1k hh)", xy=(x12, y12), xytext=(x12 + 60, y12 + 90),
                    arrowprops=dict(arrowstyle="->", color="#333333", lw=1.0),
                    fontsize=8.5, fontweight="bold", color="#111111",
                    bbox=dict(boxstyle="round,pad=0.2", fc="#FFFFFF", ec="#666666", lw=0.8))

    # -------------------------------------------------------------------------
    # RIGHT PANEL: Sorted Horizontal Bar Chart
    # -------------------------------------------------------------------------
    y_positions = np.arange(len(df_sorted))
    rates = df_sorted["rate_per_1k_hh"].values
    codes = df_sorted["code"].values
    labels = [f"{r['code']} {r['district']} ({r['zone']})" for _, r in df_sorted.iterrows()]

    # Bar colors:
    # Highlight D13 (Mehrabad) in Vermilion (both lists)
    # Highlight D12, D11 in Amber (top rate, rural)
    # Highlight D17, D24 in Slate Blue with hatch (raw count trap)
    # Others neutral light grey
    bar_colors = []
    for c in codes:
        if c == "D13":
            bar_colors.append("#D55E00")  # Vermilion: On both lists
        elif c in ["D12", "D11"]:
            bar_colors.append("#E69F00")  # Amber: Top rate, masked by small population
        elif c in ["D17", "D24"]:
            bar_colors.append("#708090")  # Slate Grey: Raw count trap
        else:
            bar_colors.append("#D0D5DD")  # Muted grey baseline

    bars = ax_bar.barh(y_positions, rates, color=bar_colors, edgecolor="#444444", linewidth=0.5, height=0.72)

    # National average dashed benchmark line
    ax_bar.axvline(national_pooled_rate, color="#B22222", linestyle="--", linewidth=1.4, alpha=0.9,
                   label=f"National Pooled Rate: {national_pooled_rate:.1f} per 1,000 households")

    # Format Axes
    ax_bar.set_yticks(y_positions)
    ax_bar.set_yticklabels(labels, fontsize=8.5)
    ax_bar.set_xlim(0, 58)
    ax_bar.set_xlabel("Interruptions per 1,000 Billed Domestic Connections (Households)", fontsize=10.5, fontweight="bold")
    ax_bar.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC", axis="x")
    ax_bar.set_title("B. Ranked Service Quality vs. National Benchmark\nZero baseline, sorted descending (worst at top)",
                     loc="left", fontsize=11, fontweight="bold", pad=8)

    # Value labels on top bars
    for idx, (c, val) in enumerate(zip(codes, rates)):
        if c in ["D12", "D11", "D13"]:
            ax_bar.text(val + 0.6, idx, f"{val:.1f}", va="center", fontsize=8.5, fontweight="bold", color="#801000")
        elif c in ["D17", "D24"]:
            ax_bar.text(val + 0.6, idx, f"{val:.1f} (raw rank #{1 if c=='D17' else 3})", va="center", fontsize=8.0, color="#2F4F4F")

    # Explanatory Callouts on Bar Chart
    ax_bar.annotate("D13 Mehrabad: THE BOARD FINDING\nSole district in Top-3 for both raw outages (55.9k, #2)\nand failure rate (50.3/1k hh, #3). Severe grid distress.",
                    xy=(50.34, 21), xytext=(24, 18.5),
                    arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.3),
                    fontsize=8.5, fontweight="bold", color="#801000",
                    bbox=dict(boxstyle="round,pad=0.3", fc="#FFF0EC", ec="#D55E00", lw=1.1))

    ax_bar.annotate("THE RAW-COUNT TRAP: D17 & D24\nRank #1 and #3 by raw outage count (63.2k & 43.7k)\nsolely due to sheer size, but service is BETTER than national avg (40.4 & 42.5).\nAllocating budget by raw count starves true crisis areas D12 & D11.",
                    xy=(40.37, 7), xytext=(12, 2.5),
                    arrowprops=dict(arrowstyle="->", color="#2F4F4F", lw=1.1),
                    fontsize=8.2, color="#1B3636",
                    bbox=dict(boxstyle="round,pad=0.3", fc="#F0F4F8", ec="#708090", lw=1.0))

    # Legend on Bar Chart
    ax_bar.legend(loc="lower right", framealpha=0.92, fontsize=8.5)

    # Overall Super Title
    fig.suptitle("Where is Supply Least Reliable? Service Crisis Concentrates in D12 (Lashkar), D11 (Kotla), and D13 (Mehrabad)\n"
                 "Raw Outage Counts Deceive by Pointing at D17 and D24, Whose Actual Interruption Rates Fall Below National Average",
                 fontsize=12.5, fontweight="bold", y=0.98)

    # Declared Parameters & Source Note
    param_text = ("Parameters: Metric normalized as (Outages / Households) × 1,000; D21 households repaired to 182,000; equal-area conic projection;\n"
                  "5-class Jenks natural breaks: [30.4, 33.5, 36.2, 42.7, 45.8, 50.9]; sorted bar chart with zero baseline; national pooled benchmark = 43.7 / 1,000 hh.")
    
    source_text = ("Source: National Grid Authority Asset Management Register (district_grid.csv). Synthetic data, CDB601220 Week 6.\n"
                   "Audience & Decision: Prepared for the Board of Directors to determine capital reliability budget allocation across 24 federation districts.")

    out_path = os.path.join(HERE, "partC_figure.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Task C Board Figure saved to: {out_path}")

if __name__ == "__main__":
    build_board_figure()

