"""
partD_bubble.py - Part D1: Four-Variable Bubble Chart.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Channels:
- x: gdp_pc (log scale, multiplicative spread $283 to $120,219)
- y: healthcare_access (0–100 bounded scale)
- area: pop_m (calibrated sizes=(35, 750) pt², area ~ pop_m)
- hue: region (six qualitative categories, color-blind safe)

Includes:
- Size legend with 3 reference circles carrying real values (1M, 50M, 350M)
- Direct labels for key reference nations (Aldonia, Wessant, Ironvale, Vornath)
- Explicit declared decision regarding the gdp_pc outlier (Aldonia at $120k)
- Exported at 300 DPI via vizlib.save_fig().
"""

import os
import sys
import math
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
FIG_PATH = os.path.join(OUTPUT_DIR, "partD_bubble.png")


def build_figure():
    print("=" * 80)
    print("PART D1: THE FOUR-VARIABLE BUBBLE CHART")
    print("=" * 80)

    df = pd.read_csv(os.path.join(DATA_DIR, "health_indicators.csv"))
    print(f"Loaded {len(df)} countries across {df.region.nunique()} regions.")

    # Size calibration from Part B1: sizes=(35, 750) pt^2
    s_min, s_max = 35.0, 750.0
    p_min, p_max = df.pop_m.min(), df.pop_m.max()
    s_scaled = s_min + (df.pop_m - p_min) / (p_max - p_min) * (s_max - s_min)

    # Palette for regions (discrete qualitative hues, Slide 40)
    regions = sorted(df.region.unique())
    reg_colors = {
        regions[0]: PALETTE["series"][0],    # Blue
        regions[1]: PALETTE["highlight"],    # Vermilion
        regions[2]: PALETTE["series"][2],    # Bluish green
        regions[3]: "#E69F00",               # Amber
        regions[4]: PALETTE["series_4th"],   # Purple
        regions[5]: "#56B4E9"                # Sky blue
    }

    fig, ax = plt.subplots(figsize=(9.5, 6.5))

    # Plot marks by region
    for r in regions:
        sub = df[df.region == r]
        ax.scatter(sub.gdp_pc, sub.healthcare_access,
                   s=s_scaled.loc[sub.index],
                   color=reg_colors[r], label=r, alpha=0.74,
                   edgecolor="white", linewidth=0.8, zorder=3)

    # Channel configuration
    ax.set_xscale("log")
    ax.set_xlim(180, 200000)
    ax.set_ylim(0, 105)
    ax.set_xlabel("GDP per capita (USD/person/year, log scale)", fontweight="bold", fontsize=9.5)
    ax.set_ylabel("Healthcare Access Index (0–100 Scale)", fontweight="bold", fontsize=9.5)
    
    # Title stating finding (Week 1 Rule)
    ax.set_title("Healthcare Access Strongly Correlates with Log GDP per Capita;\n"
                 "Calibrated Bubble Area Encodes Population Without Occlusion",
                 pad=14, fontweight="bold", fontsize=11.5)

    # Subtitle declaring parameters & outlier handling
    ax.text(0.0, 1.02, "Scaling: Log10 x-axis · Area: sizes=(35, 750) pt² (area ∝ pop_m) · Outlier: Aldonia ($120,219, 9.2× next highest) retained on log scale",
            transform=ax.transAxes, fontsize=8, color=PALETTE["ink_soft"])

    # Direct labels for reference countries
    direct_labeled = [
        {"name": "Aldonia", "text": "Aldonia\n($120.2k, 1.9M)", "offset": (1.12, 1.0)},
        {"name": "Wessant", "text": "Wessant\n($2.6k, 353.4M)", "offset": (1.18, -4.0)},
        {"name": "Ironvale", "text": "Ironvale\n($283, 0.6M)", "offset": (1.20, -1.0)},
        {"name": "Vornath", "text": "Vornath\n($11.1k, 238.0M)", "offset": (1.18, -2.0)},
        {"name": "Tarrowin", "text": "Tarrowin\n($400, 71.9M)", "offset": (1.15, -4.0)}
    ]
    for dl in direct_labeled:
        row = df[df.country == dl["name"]].iloc[0]
        ax.annotate(dl["text"],
                    xy=(row.gdp_pc, row.healthcare_access),
                    xytext=(row.gdp_pc * dl["offset"][0], row.healthcare_access + dl["offset"][1]),
                    fontsize=7.5, fontweight="bold", color=PALETTE["ink"],
                    arrowprops=dict(arrowstyle="->", color=PALETTE["ink_soft"], lw=0.7, shrinkA=3, shrinkB=3))

    # Declarative Outlier Box
    ax.annotate("Outlier Decision: Aldonia ($120,219 pc, 9.2× next highest)\n"
                "Retained without truncation; log scale allows full visualization\n"
                "without compressing the lower $200–$15,000 range.",
                xy=(120219, 71.0), xytext=(22000, 30.0),
                arrowprops=dict(arrowstyle="->", color=PALETTE["ink_soft"], lw=1.0),
                fontsize=7.8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFFDF0", ec="#D4AC0D", lw=0.8))

    # Region Legend (Category identity)
    leg_reg = ax.legend(title="Region (Hue = Identity)", loc="upper left", bbox_to_anchor=(1.02, 1.0),
                        frameon=False, fontsize=8, title_fontsize=8.5)
    ax.add_artist(leg_reg)

    # Size Legend (Slide 11: 3 reference circles with real values)
    ref_pops = [1.0, 50.0, 350.0]
    ref_handles = []
    for rp in ref_pops:
        s_val = s_min + (rp - p_min) / (p_max - p_min) * (s_max - s_min)
        ref_handles.append(ax.scatter([], [], s=s_val, color=PALETTE["muted"],
                                      alpha=0.65, edgecolor=PALETTE["ink"], linewidth=0.7,
                                      label=f"{rp:.0f} Million"))
    ax.legend(handles=ref_handles, title="Population (Mark Area)", loc="lower left",
              bbox_to_anchor=(1.02, 0.05), frameon=False, fontsize=8, title_fontsize=8.5,
              labelspacing=1.6, borderpad=0.8)

    save_fig(fig, FIG_PATH)
    plt.close(fig)
    print(f"Exported Part D1 Figure: {FIG_PATH} at 300 DPI.")


if __name__ == "__main__":
    build_figure()

