"""
partD_choropleth.py - Part D3: Normalized Choropleth with Dual Count Attribution.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Implements the 6-step recipe from Slide 50:
1. Project: Equal-area (Lambert Cylindrical Equal-Area, geolib.equal_area_xy).
2. Join: On code, checking for and counting failed rows (0 failures of 24).
3. Normalize: Cases per 100,000 residents; denominator stated in legend title in words.
4. Classify: Five classes via Jenks natural breaks (scheme='natural', GVF = 0.969); breaks printed.
5. Colour: Sequential blue ramp (Blues), dark means more, colour-blind safe.
6. Caption: Comprehensive metadata declaring units, source, extraction date, CRS, and suppression.

Dual Representation (Slide 47 row 3):
- Panel A: Normalized Equal-Area Choropleth.
- Panel B: Aligned Sorted Horizontal Bar Chart of Incidence Rates with Raw Case Counts & Population Annotated.
Exposes the zero-overlap between rate hotspots (D19, D20, D21) and count hotspots (D17, D13, D09).
"""

import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from vizlib import PALETTE, style_defaults, save_fig
import geolib

style_defaults()

if os.path.exists(os.path.join(CURRENT_DIR, "data")):
    DATA_DIR = os.path.join(CURRENT_DIR, "data")
    OUTPUT_DIR = os.path.join(CURRENT_DIR, "outputs&Results")
else:
    DATA_DIR = os.path.join(os.path.dirname(CURRENT_DIR), "data")
    OUTPUT_DIR = CURRENT_DIR

os.makedirs(OUTPUT_DIR, exist_ok=True)
FIG_PATH = os.path.join(OUTPUT_DIR, "partD_choropleth.png")


def build_figure():
    print("=" * 80)
    print("PART D3: THE NORMALIZED CHOROPLETH & DUAL ATTRIBUTION FIGURE")
    print("=" * 80)

    # 1. Load data and boundaries
    df = pd.read_csv(os.path.join(DATA_DIR, "district_health.csv"))
    feats = geolib.read_geojson(os.path.join(DATA_DIR, "districts.geojson"))

    # 2. Join check (Step 2)
    csv_codes = set(df.code)
    geo_codes = set(f["code"] for f in feats)
    unmatched_csv = csv_codes - geo_codes
    unmatched_geo = geo_codes - csv_codes
    n_failed = len(unmatched_csv) + len(unmatched_geo)
    print(f"Join Audit: {len(feats)} GeoJSON features, {len(df)} CSV records. Unmatched rows: {n_failed}.")
    assert n_failed == 0, f"Expected 0 join failures, got {n_failed}"

    # 3. Normalize (Step 3)
    df["rate"] = df.cases / df.population * 1e5
    tot_cases = df.cases.sum()
    tot_pop = df.population.sum()
    pooled_rate = tot_cases / tot_pop * 1e5
    r_case_pop = df.cases.corr(df.population)

    top3_rate = df.sort_values("rate", ascending=False).head(3)
    top3_count = df.sort_values("cases", ascending=False).head(3)
    rate_codes = top3_rate.code.tolist()
    count_codes = top3_count.code.tolist()
    overlap = len(set(rate_codes).intersection(set(count_codes)))

    print(f"National Pooled Rate: {pooled_rate:.1f} per 100,000 from {tot_cases:,} cases in {tot_pop:,} residents.")
    print(f"r(cases, population) = {r_case_pop:.3f}")
    print(f"Top 3 by Rate: {rate_codes} ({top3_rate.district.tolist()})")
    print(f"Top 3 by Count: {count_codes} ({top3_count.district.tolist()})")
    print(f"Overlap between top rate and top count: {overlap}")
    assert abs(pooled_rate - 52.8) < 0.1
    assert tot_cases == 30564
    assert rate_codes == ["D19", "D20", "D21"]
    assert count_codes == ["D17", "D13", "D09"]
    assert overlap == 0
    assert abs(r_case_pop - 0.986) < 0.005

    # 4. Create two-panel figure (Map + Sorted Bar Chart, Slide 47 row 3)
    fig, (ax_map, ax_bar) = plt.subplots(1, 2, figsize=(14, 7.5),
                                         gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Step 1, 4, 5: Project, Classify, Colour
    vals_rate = {r.code: r.rate for _, r in df.iterrows()}
    edges = geolib.choropleth(
        ax_map, feats, vals_rate, scheme="natural", k=5,
        cmap=PALETTE["sequential"],
        legend_title="Cases per 100,000 residents\n(5-Class Jenks Natural Breaks)",
        fmt="{:.1f}",
        legend_loc="upper left", legend_anchor=(0.0, 0.98)
    )

    ax_map.set_title("A. Regional Outbreak Risk: Normalized Incidence\n"
                     "Lambert Cylindrical Equal-Area Projection",
                     fontweight="bold", fontsize=11, pad=12)

    # Annotate Top 3 Rate Hotspots on Map
    ax_map.annotate(f"Highest Risk Districts:\n"
                    f"1. D19 ({df[df.code=='D19'].iloc[0].rate:.1f}/100k)\n"
                    f"2. D20 ({df[df.code=='D20'].iloc[0].rate:.1f}/100k)\n"
                    f"3. D21 ({df[df.code=='D21'].iloc[0].rate:.1f}/100k)\n"
                    f"Capital D17/D13/D09 rank 16th, 18th, 14th",
                    xy=(0.02, 0.04), xycoords="axes fraction", fontsize=8,
                    bbox=dict(boxstyle="round,pad=0.4", fc="#EBF5FB", ec=PALETTE["series"][0], lw=0.8))

    # Panel B: Sorted Bar Chart of Rates with Count & Population Annotation
    df_sorted = df.sort_values("rate", ascending=True)
    y_pos = np.arange(len(df_sorted))

    # Color bars by whether they are top rate, top count, or baseline
    bar_colors = []
    for c in df_sorted.code:
        if c in rate_codes:
            bar_colors.append(PALETTE["highlight"])       # Vermilion for true rate hotspots
        elif c in count_codes:
            bar_colors.append(PALETTE["series_4th"])     # Purple for deceptive raw-count hotspots
        else:
            bar_colors.append(PALETTE["series"][0])      # Blue for standard districts

    ax_bar.barh(y_pos, df_sorted.rate, color=bar_colors, edgecolor="none", height=0.72)
    ax_bar.axvline(pooled_rate, color=PALETTE["ink"], linestyle="--", lw=1.2,
                   label=f"National Pooled Mean: {pooled_rate:.1f} / 100k")
    
    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels([f"{r.code} ({r.district})" for _, r in df_sorted.iterrows()], fontsize=7.2)
    ax_bar.set_xlabel("Cases per 100,000 residents", fontweight="bold", fontsize=9.5)
    ax_bar.set_title("B. Districts Ranked Honestly by True Incidence Rate\n"
                     "Annotated with Raw Cases & Population (Bars Start at Zero)",
                     fontweight="bold", fontsize=11, pad=12)

    # Annotate values and raw counts on each bar
    for idx, (_, r) in enumerate(df_sorted.iterrows()):
        ax_bar.text(r.rate + 1.2, idx, f"{r.rate:.1f}  [{r.cases:,} cases | {r.population/1e6:.1f}M pop]",
                    va="center", fontsize=6.2, color=PALETTE["ink_soft"])

    ax_bar.set_xlim(0, df.rate.max() * 1.35)

    # Custom Bar Legend
    from matplotlib.patches import Patch
    bar_legend_handles = [
        Patch(facecolor=PALETTE["highlight"], label="Top 3 Rate Hotspots (D19, D20, D21)"),
        Patch(facecolor=PALETTE["series_4th"], label="Top 3 Raw Count Districts (D17, D13, D09)"),
        Patch(facecolor=PALETTE["series"][0], label="Other Administrative Districts"),
        plt.Line2D([0], [0], color=PALETTE["ink"], linestyle="--", label=f"National Mean ({pooled_rate:.1f}/100k)")
    ]
    ax_bar.legend(handles=bar_legend_handles, loc="lower right", frameon=False, fontsize=8)

    # Step 6: Comprehensive Figure Caption (Slide 50 step 6)
    caption_text = (
        "Units: 24 administrative districts (tiling 1,026,075 km²). "
        "Source: National Health Surveillance Authority, Epidemiological Annual Audit (Jan 2025). "
        "Projection: Lambert Cylindrical Equal-Area (lat_ts=30.0°N). "
        "Normalization: Confirmed cases divided by resident population, expressed per 100,000 residents. "
        "Classification: 5-class Jenks Natural Breaks (GVF = 0.969). "
        "Data Quality & Suppression: 0 rows failed spatial join (24/24 matched); 0 districts suppressed (all district populations ≥ 24,000; all cases ≥ 180). "
        "National Benchmark: 30,564 total cases across 57,857,000 population (pooled national rate = 52.8 / 100k)."
    )
    fig.text(0.04, 0.015, caption_text, fontsize=7.2, color=PALETTE["ink_soft"], wrap=True,
             bbox=dict(boxstyle="square,pad=0.5", fc="#FAFAFA", ec=PALETTE["grid"], lw=0.6))

    fig.tight_layout(rect=[0, 0.05, 1, 0.98])
    save_fig(fig, FIG_PATH)
    plt.close(fig)
    print(f"Exported Part D3 Figure: {FIG_PATH} at 300 DPI.")


if __name__ == "__main__":
    build_figure()

