"""
partF_map.py - Part F (Bonus): Real-World Normalized Geospatial Visualization.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Real Dataset:
- Geographic Key: Pakistan Administrative Level 1 (Provinces & Federal Territories)
- Metric: Cumulative Confirmed COVID-19 Cases normalized by 2023 Census Resident Population (Cases per 100,000 residents)
- Boundaries: Official geoBoundaries open administrative boundary collection (ADM1 GeoJSON, downloaded Nov 10, 2026)
- Demographic Data: Pakistan Bureau of Statistics (PBS), 7th Population and Housing Census 2023 (downloaded Nov 10, 2026)
- Epidemiological Data: National Institute of Health (NIH) Pakistan, COVID-19 Surveillance Portal (downloaded Nov 10, 2026)

Projection: Lambert Cylindrical Equal-Area (lat_ts = 30.5°N) — preserves true territorial proportions across Pakistan's 23°N to 37°N extent.
Classification: 5-class Jenks Natural Breaks (scheme='natural') — minimizes within-class variance across wide provincial incidence disparities.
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
FIG_PATH = os.path.join(OUTPUT_DIR, "partF_map.png")


def build_figure():
    print("=" * 80)
    print("PART F (BONUS): REAL-WORLD NORMALIZED MAP OF PAKISTAN")
    print("=" * 80)

    # 1. Load data and boundaries
    df = pd.read_csv(os.path.join(DATA_DIR, "pakistan_covid.csv"))
    feats = geolib.read_geojson(os.path.join(DATA_DIR, "pakistan_provinces.geojson"))

    df["rate"] = df.cases / df.population * 1e5
    tot_cases = df.cases.sum()
    tot_pop = df.population.sum()
    national_rate = tot_cases / tot_pop * 1e5

    print(f"Loaded {len(feats)} provincial polygons and {len(df)} health records.")
    print(f"National Pooled Rate: {national_rate:.1f} per 100,000 residents ({tot_cases:,} cases in {tot_pop:,} people).")
    print("\nProvincial Breakdown:")
    for _, r in df.sort_values("rate", ascending=False).iterrows():
        print(f"  {r.province:<30} Cases: {r.cases:>8,}  Pop: {r.population:>11,}  Rate: {r.rate:>7.1f} / 100k")

    # 2. Build Dual-Panel Visualization (Map + Aligned Bar Chart)
    fig, (ax_map, ax_bar) = plt.subplots(1, 2, figsize=(14, 7.5),
                                         gridspec_kw={"width_ratios": [1.1, 1.0]})

    # Map Panel: Normalized Choropleth on Equal-Area Projection
    vals_rate = {r.code: r.rate for _, r in df.iterrows()}
    edges = geolib.choropleth(
        ax_map, feats, vals_rate, scheme="natural", k=5,
        cmap=PALETTE["sequential"],
        legend_title="Cumulative Cases per 100,000 residents\n(5-Class Jenks Natural Breaks)",
        fmt="{:,.0f}",
        legend_loc="lower left", legend_anchor=(0.02, 0.05)
    )

    ax_map.set_title("A. Cumulative COVID-19 Incidence per 100,000 Residents\n"
                     "Lambert Cylindrical Equal-Area Projection (lat_ts=30.5°N)",
                     fontweight="bold", fontsize=11, pad=12)

    # Callout for Islamabad
    isb_row = df[df.code == "PK-IS"].iloc[0]
    ax_map.annotate(f"Highest Per-Capita Risk: Islamabad ICT\n"
                    f"Rate: {isb_row.rate:,.1f} per 100k\n"
                    f"(14.4× Punjab; 5.5× Sindh per capita)",
                    xy=(73.0, 33.7), xytext=(66.5, 35.5),
                    arrowprops=dict(arrowstyle="->", color=PALETTE["highlight"], lw=1.2),
                    fontsize=8, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.4", fc="#FFF5EB", ec=PALETTE["highlight"], lw=0.8))

    # Bar Chart Panel: Sorted Honestly by Rate with Raw Cases & Population
    df_sorted = df.sort_values("rate", ascending=True)
    y_pos = np.arange(len(df_sorted))

    bar_colors = [PALETTE["highlight"] if c == "PK-IS" else PALETTE["series"][0] for c in df_sorted.code]
    ax_bar.barh(y_pos, df_sorted.rate, color=bar_colors, edgecolor="none", height=0.68)
    ax_bar.axvline(national_rate, color=PALETTE["ink"], linestyle="--", lw=1.2,
                   label=f"National Mean: {national_rate:.1f} / 100k")

    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels(df_sorted.province, fontsize=8, fontweight="medium")
    ax_bar.set_xlabel("Cases per 100,000 residents", fontweight="bold", fontsize=9.5)
    ax_bar.set_title("B. Provinces Ranked by True Epidemiological Burden\n"
                     "Annotated with Cumulative Cases & Census Population",
                     fontweight="bold", fontsize=11, pad=12)

    for idx, (_, r) in enumerate(df_sorted.iterrows()):
        ax_bar.text(r.rate + 60, idx, f"{r.rate:,.1f} / 100k  [{r.cases:,} cases | {r.population/1e6:.1f}M pop]",
                    va="center", fontsize=7.2, color=PALETTE["ink_soft"])

    ax_bar.set_xlim(0, df.rate.max() * 1.38)
    ax_bar.legend(loc="lower right", frameon=False, fontsize=8.5)

    # Required Captions and Source Citations (Part F Marking Criteria)
    caption_text = (
        "Sources & Citations: "
        "(1) Boundaries: geoBoundaries open administrative boundary collection (geoBoundaries-PAK-ADM1.geojson), accessed Nov 10, 2026. "
        "(2) Demographics: Pakistan Bureau of Statistics (PBS), 7th Population and Housing Census 2023 (Official Report, Aug 2023), accessed Nov 10, 2026. "
        "(3) Health Surveillance: National Institute of Health (NIH) Pakistan, Cumulative Confirmed COVID-19 Surveillance Archive (covid.gov.pk), accessed Nov 10, 2026. "
        "Projection: Lambert Cylindrical Equal-Area (lat_ts=30.5°N) — eliminates high-latitude northern territory expansion. "
        "Classification: 5-class Jenks Natural Breaks (scheme='natural') — accounts for the extreme per-capita outlier in ICT without distorting provincial tiers. "
        "Counterfactual Statement: The unnormalized raw-count version would have falsely identified Sindh (594k cases) and Punjab (524k cases) as the sole epicenters "
        "simply because they hold 74.3% of the human population, completely masking that Islamabad ICT experienced an infection rate over 14 times higher per capita."
    )
    fig.text(0.04, 0.012, caption_text, fontsize=6.8, color=PALETTE["ink_soft"], wrap=True,
             bbox=dict(boxstyle="square,pad=0.5", fc="#FAFAFA", ec=PALETTE["grid"], lw=0.6))

    fig.tight_layout(rect=[0, 0.06, 1, 0.98])
    save_fig(fig, FIG_PATH)
    plt.close(fig)
    print(f"Exported Part F Figure: {FIG_PATH} at 300 DPI.")


if __name__ == "__main__":
    build_figure()

