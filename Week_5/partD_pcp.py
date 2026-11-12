"""
partD_pcp.py - Part D2: Parallel Coordinates Plot with Brushing.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Three Decisions Declared on the Figure:
1. Scaling: Percentile rank (how='rank') to prevent outlier Aldonia ($120k) from crushing GDP variance.
2. Axis Order: Computed via geolib.corr_chain() greedy rule by |r|:
   healthcare_access -> cases_per_100k -> urban_pct -> median_age -> gdp_pc.
3. Clutter Control: Grey background lines for all 60 countries (alpha=0.45), brushed highlighting
   in bold vermilion for Region 'Caldera' (lowest healthcare access cluster).

Identifies Two Explicit Relationships:
- Adjacent Axes 1 & 2 (healthcare_access <-> cases_per_100k): Severe inverse correlation (r = -0.799)
  exhibiting a prominent X-shaped crossing waist.
- Adjacent Axes 2 & 3 (cases_per_100k <-> urban_pct): Moderate positive association (r = +0.58)
  showing parallel upward bundles.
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
FIG_PATH = os.path.join(OUTPUT_DIR, "partD_pcp.png")


def build_figure():
    print("=" * 80)
    print("PART D2: THE PARALLEL COORDINATES PLOT")
    print("=" * 80)

    df = pd.read_csv(os.path.join(DATA_DIR, "health_indicators.csv"))
    num_cols = ["gdp_pc", "healthcare_access", "urban_pct", "median_age", "cases_per_100k"]

    # 1. Axis ordering via greedy correlation chain (Slide 24)
    ordered_cols = geolib.corr_chain(df, num_cols)
    print(f"Computed Greedy Axis Order: {' -> '.join(ordered_cols)}")
    assert ordered_cols == ["healthcare_access", "cases_per_100k", "urban_pct", "median_age", "gdp_pc"]

    # 2. Brushing selection: Region 'Caldera' (acute low healthcare & high case burden)
    brushed_region = "Caldera"
    hl_mask = (df.region == brushed_region).to_numpy()
    n_brushed = hl_mask.sum()
    print(f"Brushed Region: {brushed_region} (n = {n_brushed} countries)")

    fig, ax = plt.subplots(figsize=(10, 6.2))

    # Draw PCP using geolib.pcp with rank scaling
    geolib.pcp(ax, df, ordered_cols, how="rank", highlight=hl_mask,
               hl_color=PALETTE["highlight"], bg_color=PALETTE["muted"],
               lw_bg=0.75, lw_hl=2.0, alpha_bg=0.45)

    # Title stating finding (Week 1 Rule)
    ax.set_title("Inverse Relationship Between Healthcare Access and Disease Incidence\n"
                 "Greedy Correlation Axis Order Exposes Multi-Attribute Vulnerability",
                 pad=24, fontweight="bold", fontsize=11.5)

    # Subtitle declaring the three decisions (Lecture 9 Rules)
    decision_text = (
        "Decisions Declared: (1) Scaling: Percentile rank [0, 1] avoids outlier crushing (Aldonia $120k) · "
        "(2) Axis Order: Greedy chain by |r| (geolib.corr_chain) · "
        f"(3) Clutter Control: Grey background (n=60), brushed {brushed_region} (n={n_brushed}) in bold vermilion"
    )
    ax.text(0.5, 1.055, decision_text, transform=ax.transAxes, ha="center",
            fontsize=7.8, color=PALETTE["ink_soft"], fontweight="medium")

    # Annotate Relationship 1: Healthcare Access vs Cases per 100k (X-waist)
    ax.annotate("Relationship 1 (Axes 1 & 2):\n"
                "Strong Inverse Correlation (r = -0.799)\n"
                "Tight X-shaped crossing waist: high access\n"
                "nations strictly bottom-out in case rates",
                xy=(0.5, 0.48), xytext=(0.2, 0.78),
                arrowprops=dict(arrowstyle="->", color=PALETTE["highlight"], lw=1.2),
                fontsize=7.8, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF5EB", ec=PALETTE["highlight"], lw=0.8))

    # Annotate Relationship 2: Cases per 100k vs Urban Pct (Parallel flow)
    ax.annotate("Relationship 2 (Axes 2 & 3):\n"
                "Positive Association (r = +0.58)\n"
                "Parallel upward polyline bundle:\n"
                "higher urbanization concentrates transmission",
                xy=(1.5, 0.65), xytext=(1.65, 0.85),
                arrowprops=dict(arrowstyle="->", color=PALETTE["series"][0], lw=1.2),
                fontsize=7.8, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.4", fc="#EBF5FB", ec=PALETTE["series"][0], lw=0.8))

    # Annotate Brushed Caldera Profile
    ax.annotate(f"Brushed: Region '{brushed_region}'\n"
                "Consistently low access (<30 index),\n"
                "extreme incidence (>120/100k), and\n"
                "lowest median age (<25 yrs).",
                xy=(0.0, 0.15), xytext=(-0.05, 0.55),
                arrowprops=dict(arrowstyle="->", color=PALETTE["highlight"], lw=1.0),
                fontsize=7.5,
                bbox=dict(boxstyle="round,pad=0.35", fc="#FFFFFF", ec=PALETTE["highlight"], lw=0.8))

    # Footnote declaring rank scaling and real value bounds
    ax.text(0.5, -0.09, "Note: Vertical axes are percentile-rank scaled to display relative distribution; real observed min and max values are printed at axis limits.",
            transform=ax.transAxes, ha="center", fontsize=7.5, color=PALETTE["ink_soft"])

    save_fig(fig, FIG_PATH)
    plt.close(fig)
    print(f"Exported Part D2 Figure: {FIG_PATH} at 300 DPI.")


if __name__ == "__main__":
    build_figure()

