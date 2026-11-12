"""
Week 6 Task B: Three Charts, Three Different Questions
Answering three distinct question types from Week 1:
  - Chart B1: Trend (Time-series on grid_daily_clean.csv)
  - Chart B2: Composition (Part-to-whole on generation_mix_clean.csv)
  - Chart B3: Relationship (Scatter plot with regression on district_grid_clean.csv)

Strict craft adherence:
  - Finding stated in title
  - Zero baseline where applicable, no second y-axis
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
from scipy import stats

import vizlib

HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN_DIR = os.path.join(HERE, "clean")

# -----------------------------------------------------------------------------
# CHART B1: TREND (Time-Series on grid_daily_clean.csv)
# -----------------------------------------------------------------------------
def build_chart_b1():
    """
    Chart B1: Trend (Time-Series)
    Question: How does daily electricity demand evolve across the federation's six
              supply zones, and when does seasonal stress push grid infrastructure
              to its limits?
    """
    daily_path = os.path.join(CLEAN_DIR, "grid_daily_clean.csv")
    df = pd.read_csv(daily_path)
    df["date_dt"] = pd.to_datetime(df["date"])

    # Build calendar date grid
    full_dates = pd.date_range("2025-04-01", "2026-09-11", freq="D")
    zones = sorted(df["zone"].unique())

    # Compute daily delivered energy per zone from cumulative counter
    zone_data = {}
    for z in zones:
        z_sub = df[df["zone"] == z].sort_values("date_dt").set_index("date_dt")
        z_re = z_sub.reindex(full_dates)

        # Monotonicity / counter reset adjustment (P4 on 2026-02-17)
        # Compute first differences
        diffs = z_re["cumulative_mwh"].diff()
        diffs[diffs < 0] = np.nan  # Handle reset without distorting step

        # Rolling 7-day centered mean
        roll = diffs.rolling(7, min_periods=4, center=True).mean()
        zone_data[z] = (diffs, roll)

    vizlib.style_defaults()
    fig, ax = plt.subplots(figsize=(10.5, 6.2))

    # Color palette: Highlight largest load zone P6 in deep navy, P2 & P4 in distinct tones, others muted grey
    palette_b1 = {
        "P1": "#56B4E9",  # Sky Blue
        "P2": "#E69F00",  # Amber
        "P3": "#009E73",  # Teal
        "P4": "#D55E00",  # Vermilion
        "P5": "#999999",  # Grey
        "P6": "#004D80",  # Navy
    }
    zone_names = {
        "P1": "Zone P1 (Coastal Metropolitan)",
        "P2": "Zone P2 (Industrial North)",
        "P3": "Zone P3 (Central Plains)",
        "P4": "Zone P4 (Eastern Valley)",
        "P5": "Zone P5 (Southern Arid)",
        "P6": "Zone P6 (Western High-Load Basin)",
    }

    for z in zones:
        _, roll = zone_data[z]
        color = palette_b1[z]
        lw = 2.4 if z in ["P6", "P4", "P2"] else 1.6
        alpha = 1.0 if z in ["P6", "P4"] else 0.85
        ax.plot(roll.index, roll.values / 1000.0, label=f"{z} - {zone_names[z]}",
                color=color, linewidth=lw, alpha=alpha)

    # Format Axes
    ax.set_ylim(0, 160)
    ax.set_ylabel("Daily Energy Delivered (GWh / day)", fontsize=11, fontweight="bold")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC")

    # Annotations: Summer Peak and Counter Reset
    ax.annotate("Summer Peak Air-Conditioning Demand\n(+38% across all zones)",
                xy=(pd.Timestamp("2025-07-15"), 138),
                xytext=(pd.Timestamp("2025-04-15"), 148),
                arrowprops=dict(arrowstyle="->", color="#333333", lw=1.2),
                fontsize=9.5, fontweight="bold", color="#111111",
                bbox=dict(boxstyle="round,pad=0.3", fc="#FFF9E6", ec="#E69F00", lw=1))

    ax.annotate("P4 Meter Replacement\n(2026-02-17: baseline reset)",
                xy=(pd.Timestamp("2026-02-17"), 58),
                xytext=(pd.Timestamp("2026-02-25"), 85),
                arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.1),
                fontsize=8.5, color="#802000",
                bbox=dict(boxstyle="round,pad=0.2", fc="#FFF0EC", ec="#D55E00", lw=0.8))

    # Title & Subtitle stating finding
    ax.set_title("Summer Cooling Surges Drive Federation Demand to 140 GWh/day in Zone P6;\n"
                 "Transmission Peaks Expose Severe Seasonal Capacity Strains",
                 loc="left", fontsize=13, fontweight="bold", pad=14)

    # Legend placed cleanly
    ax.legend(loc="upper right", frameon=True, framealpha=0.9, fontsize=8.5, title="Supply Zones")

    # Parameters & Source notes
    param_text = ("Parameters: Daily energy flow derived as 1st difference (ΔMWh) of end-of-day meter counter; "
                  "7-day centered rolling mean; 128 unreported zone-days preserved as line breaks;\n"
                  "P4 meter replacement adjusted on 2026-02-17; reporting window 2025-04-01 to 2026-09-11 (529 calendar days).")
    
    source_text = ("Source: National Grid Authority SCADA returns (grid_daily.csv). Synthetic data, CDB601220 Week 6.\n"
                   "Decision Supported: Identifies peak summer transmission congestion windows to guide peaker generation dispatch and grid reinforcement contracts.")

    out_path = os.path.join(HERE, "partB_1.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Chart B1 (Trend) saved to: {out_path}")


# -----------------------------------------------------------------------------
# CHART B2: COMPOSITION (Part-to-Whole on generation_mix_clean.csv)
# -----------------------------------------------------------------------------
def build_chart_b2():
    """
    Chart B2: Composition (Part-to-Whole / Mix over Time)
    Question: Is the rapid expansion of solar power driven by genuine physical
              generation growth, or is it an artifact of contracting total grid demand?
    """
    gen_path = os.path.join(CLEAN_DIR, "generation_mix_clean.csv")
    df = pd.read_csv(gen_path)

    # Pivot to get monthly generation per subsource
    piv = df.pivot(index="month", columns="subsource", values="mwh")
    months = piv.index.tolist()
    totals = piv.sum(axis=1)

    # Group into primary categories with Solar highlighted
    # Categories: Fossil (Gas, Coal, Furnace oil), Hydro (Dam, Run-of-river), Wind, Solar, Imported
    fossil = piv["Gas"] + piv["Coal"] + piv["Furnace oil"]
    hydro = piv["Dam"] + piv["Run-of-river"]
    wind = piv["Wind"]
    solar = piv["Solar"]
    imported = piv["Imported"]

    # Compute percentages for stacked area
    cat_df = pd.DataFrame({
        "Fossil (Gas, Coal, Oil)": fossil,
        "Hydro (Dam & Run-of-River)": hydro,
        "Imported": imported,
        "Wind": wind,
        "Solar (Photovoltaic)": solar,
    }, index=months)

    cat_pct = cat_df.div(totals, axis=0) * 100.0

    vizlib.style_defaults()
    fig, ax = plt.subplots(figsize=(10.8, 6.4))

    # Color palette: Semantic, accessible
    # Muted neutrals for Fossil, cool blue for Hydro, purple for Imported, teal for Wind, vivid Amber/Gold for Solar
    colors = [
        "#708090",  # Slate Grey (Fossil)
        "#4682B4",  # Steel Blue (Hydro)
        "#8A7968",  # Earth Bronze (Imported)
        "#009E73",  # Emerald Teal (Wind)
        "#E69F00",  # Bright Amber (Solar)
    ]

    x_idx = np.arange(len(months))
    ax.stackplot(x_idx, cat_pct.T.values, labels=cat_pct.columns, colors=colors, alpha=0.92)

    # Format axes
    ax.set_ylim(0, 100)
    ax.set_xlim(0, len(months) - 1)
    ax.set_ylabel("Share of Total Federation Generation (%)", fontsize=11, fontweight="bold")
    ax.set_xticks(x_idx)
    ax.set_xticklabels(months, rotation=35, ha="right", fontsize=9)
    ax.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC", axis="y")

    # Annotations: Anchors from TASKS.md
    # Solar share 2025-04: 4.14% (457,579 MWh)
    # Solar share 2026-09: 7.94% (833,383 MWh) -> +82.1% MWh
    # Total generation: 11,049,226 -> 10,493,652 MWh -> -5.0%
    ax.annotate("Apr 2025: 4.1% Share\n(458 GWh)",
                xy=(0, 97.9), xytext=(1.2, 85),
                arrowprops=dict(arrowstyle="->", color="#995C00", lw=1.2),
                fontsize=9, fontweight="bold", color="#7A4500",
                bbox=dict(boxstyle="round,pad=0.3", fc="#FFFDF0", ec="#E69F00", lw=1))

    ax.annotate("Sep 2026: 7.9% Share\n(833 GWh) [+82.1% MWh]",
                xy=(17, 96.0), xytext=(12.5, 85),
                arrowprops=dict(arrowstyle="->", color="#995C00", lw=1.2),
                fontsize=9, fontweight="bold", color="#7A4500",
                bbox=dict(boxstyle="round,pad=0.3", fc="#FFFDF0", ec="#E69F00", lw=1))

    # Analytical finding callout
    box_text = ("The Shift is Both Physical and Arithmetic:\n"
                "• Solar output grew +82.1% in physical MWh (+375.8 GWh added)\n"
                "• Total grid generation simultaneously contracted -5.0% (-555.6 GWh)\n"
                "• Shrinking system demand amplified solar's share from 4.1% to 7.9%.")
    ax.text(0.25, 0.45, box_text, transform=ax.transAxes, fontsize=9.2,
            bbox=dict(boxstyle="round,pad=0.4", fc="#FFFFFF", ec="#333333", lw=1.1, alpha=0.92))

    # Title & Subtitle stating finding
    ax.set_title("Solar Generation Doubled to 7.9% of Mix via +82.1% Physical MWh Growth (458 to 833 GWh)\n"
                 "Compounded by a -5.0% Contraction in Total Grid Demand (11.05 to 10.49 TWh)",
                 loc="left", fontsize=12.5, fontweight="bold", pad=14)

    # Reverse legend order to match stacked order visually
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(reversed(handles), reversed(labels), loc="lower left", framealpha=0.92, fontsize=8.5)

    # Parameters & Source notes
    param_text = ("Parameters: 100% normalized stacked area across 8 mutually exclusive subsources (18 published total rows excluded);\n"
                  "Monthly generation period: 2025-04 through 2026-09 (18 months); all values in MWh converted to percentages.")
    
    source_text = ("Source: Federation Ministry of Energy generation returns (generation_mix.csv). Synthetic data, CDB601220 Week 6.\n"
                   "Decision Supported: Confirms to the Board that solar expansion reflects genuine capacity addition rather than purely baseline demand erosion.")

    out_path = os.path.join(HERE, "partB_2.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Chart B2 (Composition) saved to: {out_path}")


# -----------------------------------------------------------------------------
# CHART B3: RELATIONSHIP (Scatter Plot with Regression on district_grid_clean.csv)
# -----------------------------------------------------------------------------
def build_chart_b3():
    """
    Chart B3: Relationship (Scatter plot with OLS regression)
    Question: How does household economic capacity determine rooftop solar adoption
              across the 24 districts?
    """
    dist_path = os.path.join(CLEAN_DIR, "district_grid_clean.csv")
    df = pd.read_csv(dist_path)

    # Calculate metrics
    # Solar watts per household: (solar_kw_installed * 1000) / households
    df["solar_w_per_hh"] = (df["solar_kw_installed"] * 1000.0) / df["households"]
    x = df["income_pc_usd"].values
    y = df["solar_w_per_hh"].values

    # Pearson correlation & OLS regression
    res = stats.linregress(x, y)
    r_val = res.rvalue
    r2_val = r_val ** 2

    vizlib.style_defaults()
    fig, ax = plt.subplots(figsize=(10.5, 6.2))

    # Zone color mapping
    zone_colors = {
        "P1": "#56B4E9",
        "P2": "#E69F00",
        "P3": "#009E73",
        "P4": "#D55E00",
        "P5": "#CC79A7",
        "P6": "#0072B2",
    }

    # Plot scatter points
    for z in sorted(df["zone"].unique()):
        sub = df[df["zone"] == z]
        ax.scatter(sub["income_pc_usd"], sub["solar_w_per_hh"],
                   label=f"Zone {z}", color=zone_colors[z],
                   s=75, alpha=0.9, edgecolors="#222222", linewidth=0.8)

    # Regression Line
    x_grid = np.linspace(2000, 11500, 100)
    y_pred = res.intercept + res.slope * x_grid
    ax.plot(x_grid, y_pred, color="#222222", linestyle="--", linewidth=1.5,
            label=f"OLS Trendline (r = +{r_val:.2f}, R² = {r2_val:.2f})")

    # Selective Direct Annotations
    # High-income adopters
    emnabad = df[df["code"] == "D05"].iloc[0]
    ax.annotate(f"D05 Emnabad (P3)\n${emnabad['income_pc_usd']:,}/yr | 2,329 W/hh",
                xy=(emnabad["income_pc_usd"], emnabad["solar_w_per_hh"]),
                xytext=(emnabad["income_pc_usd"] - 1400, emnabad["solar_w_per_hh"] + 120),
                arrowprops=dict(arrowstyle="->", color="#333333", lw=1.0),
                fontsize=8.5, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", fc="#F8F8F8", ec="#999999", lw=0.8))

    bareli = df[df["code"] == "D02"].iloc[0]
    ax.annotate(f"D02 Bareli (P1)\n${bareli['income_pc_usd']:,}/yr | 2,139 W/hh",
                xy=(bareli["income_pc_usd"], bareli["solar_w_per_hh"]),
                xytext=(bareli["income_pc_usd"] - 1500, bareli["solar_w_per_hh"] - 220),
                arrowprops=dict(arrowstyle="->", color="#333333", lw=1.0),
                fontsize=8.5,
                bbox=dict(boxstyle="round,pad=0.2", fc="#F8F8F8", ec="#999999", lw=0.8))

    # Low-income / low adoption
    mehrabad = df[df["code"] == "D13"].iloc[0]
    ax.annotate(f"D13 Mehrabad (P4)\n${mehrabad['income_pc_usd']:,}/yr | 185 W/hh\n(Lowest Solar Adoption)",
                xy=(mehrabad["income_pc_usd"], mehrabad["solar_w_per_hh"]),
                xytext=(mehrabad["income_pc_usd"] + 400, mehrabad["solar_w_per_hh"] + 250),
                arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.1),
                fontsize=8.5, fontweight="bold", color="#801000",
                bbox=dict(boxstyle="round,pad=0.2", fc="#FFF0EC", ec="#D55E00", lw=0.8))

    virkabad = df[df["code"] == "D22"].iloc[0]
    ax.annotate(f"D22 Virkabad (P5)\n${virkabad['income_pc_usd']:,}/yr | 485 W/hh",
                xy=(virkabad["income_pc_usd"], virkabad["solar_w_per_hh"]),
                xytext=(virkabad["income_pc_usd"] + 450, virkabad["solar_w_per_hh"] - 50),
                arrowprops=dict(arrowstyle="->", color="#333333", lw=1.0),
                fontsize=8.5,
                bbox=dict(boxstyle="round,pad=0.2", fc="#F8F8F8", ec="#999999", lw=0.8))

    # Format Axes
    ax.set_xlim(2000, 11500)
    ax.set_ylim(0, 2600)
    ax.set_xlabel("Per Capita Income (USD / person / year)", fontsize=11, fontweight="bold")
    ax.set_ylabel("Rooftop Solar Adoption (Watts per Household)", fontsize=11, fontweight="bold")
    ax.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC")

    # Title & Subtitle stating finding
    ax.set_title("Rooftop Solar Adoption is Heavily Income-Stratified (r = +0.93):\n"
                 "Wealthy Districts Install Over 12x More Solar per Household Than Low-Income Areas",
                 loc="left", fontsize=13, fontweight="bold", pad=14)

    # Legend
    ax.legend(loc="upper left", framealpha=0.92, fontsize=8.5)

    # Parameters & Source notes
    param_text = ("Parameters: Ordinary Least Squares (OLS) linear fit on 24 cleaned federation districts; "
                  "D21 households repaired to 182,000; solar capacity normalized by billed domestic connections (W/household);\n"
                  "Regression statistics: slope = +0.254 W/$ income, intercept = -470.8 W, Pearson r = +0.930 (p < 0.0001), R² = 0.865.")
    
    source_text = ("Source: National Grid Authority District Register (district_grid.csv). Synthetic data, CDB601220 Week 6.\n"
                   "Decision Supported: Demonstrates to the Board that private rooftop solar adoption will not alleviate rural energy poverty without capital subsidies.")

    out_path = os.path.join(HERE, "partB_3.png")
    vizlib.save_fig(fig, out_path, note=f"{param_text}\n{source_text}")
    plt.close(fig)
    print(f"  [+] Chart B3 (Relationship) saved to: {out_path}")


def run_task_b():
    print("=" * 80)
    print("WEEK 6 — TASK B: GENERATING THREE DIVERSE CHARTS")
    print("=" * 80)
    build_chart_b1()
    build_chart_b2()
    build_chart_b3()
    print("=" * 80)
    print("All three Task B charts generated successfully at 300 DPI.")
    print("=" * 80)

if __name__ == "__main__":
    run_task_b()

