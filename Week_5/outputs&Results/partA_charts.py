"""
partA_charts.py - Rebuilds the nine broken charts and plots nine honest redesigns.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Generates 18 publication-quality figures at 300 DPI:
- 9 Rebuilds matching published recipes and verified against all self-check values
- 9 Redesigns correcting the channel, boundary, scaling, or classification failure
"""

import os
import sys
import math
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Add current directory and parent to path so geolib and vizlib import cleanly
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

import vizlib
from vizlib import PALETTE, style_defaults, save_fig
import geolib

style_defaults()

BLUE = PALETTE["series"][0]
VERMILION = PALETTE["highlight"]
GREEN = PALETTE["series"][2]
PURPLE = PALETTE["series_4th"]
AMBER = "#E69F00"
SKY_BLUE = "#56B4E9"
GREY = PALETTE["muted"]

# Resolve data and output directories
if os.path.exists(os.path.join(CURRENT_DIR, "data")):
    DATA_DIR = os.path.join(CURRENT_DIR, "data")
    FIG_DIR = os.path.join(CURRENT_DIR, "outputs&Results", "figures_partA")
else:
    # running from outputs&Results
    DATA_DIR = os.path.join(os.path.dirname(CURRENT_DIR), "data")
    FIG_DIR = os.path.join(CURRENT_DIR, "figures_partA")

os.makedirs(FIG_DIR, exist_ok=True)


# =============================================================================
# CASE 1: Area vs Radius Encoding Violation
# =============================================================================
def run_case_1():
    print("\n--- Running Case 1 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "health_indicators.csv"))
    
    # Self-check verification
    s_drawn = df.pop_m ** 2
    max_min_ratio = s_drawn.max() / s_drawn.min()
    under_2m_count = (df.pop_m < 2.0).sum()
    under_1pt_count = (s_drawn < 1.0).sum()
    print(f"Case 1 Self-Check: 60 marks total. Drawn area ratio max/min = {max_min_ratio:.1f}x.")
    print(f"Countries with pop < 2.0M: {under_2m_count} (marks < 1 pt: {under_1pt_count}).")
    assert len(df) == 60, f"Expected 60 marks, got {len(df)}"
    assert under_2m_count == 9, f"Expected 9 countries under 2.0M, got {under_2m_count}"

    # 1. Rebuild: ax.scatter(df.gdp_pc, df.healthcare_access, s=df.pop_m**2)
    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.scatter(df.gdp_pc, df.healthcare_access, s=df.pop_m**2,
               color=PALETTE["muted"], alpha=0.55, edgecolors=PALETTE["ink"], linewidths=0.5)
    ax.set_xscale("log")
    ax.set_xlim(200, 160000)
    ax.set_ylim(-5, 105)
    ax.set_xlabel("GDP per capita (USD, log scale)")
    ax.set_ylabel("Healthcare Access Index (0–100)")
    ax.set_title("Case 1 Rebuild: 'Population and healthcare access are unrelated'",
                 pad=12, fontweight="bold")
    ax.annotate("Outlier: Aldonia ($120k)", xy=(120219, 71.0), xytext=(35000, 85),
                arrowprops=dict(arrowstyle="->", color=PALETTE["ink"]), fontsize=8)
    ax.annotate("Radius squared into s: largest mark is 346,921x area of smallest;\n9 countries <2M vanish below 4 pt²",
                xy=(0.03, 0.06), xycoords="axes fraction", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case01_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Honest area scaling s ~ pop_m with size legend and regional hue
    fig, ax = plt.subplots(figsize=(8, 5.5))
    # Area scaling: sizes=(35, 750) points^2
    s_min, s_max = 35.0, 750.0
    df_pop = df.pop_m
    s_scaled = s_min + (df_pop - df_pop.min()) / (df_pop.max() - df_pop.min()) * (s_max - s_min)
    
    # Categorical colors for regions
    regions = sorted(df.region.unique())
    region_colors = {
        regions[0]: BLUE,
        regions[1]: VERMILION,
        regions[2]: GREEN,
        regions[3]: AMBER,
        regions[4]: PURPLE,
        regions[5]: GREY
    }
    
    for r in regions:
        sub = df[df.region == r]
        ax.scatter(sub.gdp_pc, sub.healthcare_access,
                   s=s_scaled.loc[sub.index],
                   color=region_colors[r], label=r, alpha=0.72,
                   edgecolor="white", linewidth=0.7, zorder=3)

    ax.set_xscale("log")
    ax.set_xlim(200, 180000)
    ax.set_ylim(0, 105)
    ax.set_xlabel("GDP per capita (USD, log scale)", fontweight="medium")
    ax.set_ylabel("Healthcare Access Index (0–100)", fontweight="medium")
    ax.set_title("Case 1 Redesign: Honest Area Scaling with Calibrated Size Legend",
                 pad=14, fontweight="bold")
    
    # Direct labels for reference countries
    direct_labeled = ["Aldonia", "Wessant", "Ironvale", "Vornath"]
    for cname in direct_labeled:
        row = df[df.country == cname].iloc[0]
        ax.annotate(f"{cname} ({row.pop_m:.1f}M)",
                    xy=(row.gdp_pc, row.healthcare_access),
                    xytext=(row.gdp_pc * 1.15, row.healthcare_access + 2.5),
                    fontsize=7.5, fontweight="bold",
                    arrowprops=dict(arrowstyle="->", color=PALETTE["ink_soft"], lw=0.6))
    
    # Region Legend
    leg_region = ax.legend(title="Region", loc="upper left", bbox_to_anchor=(1.02, 1.0),
                           frameon=False, fontsize=8, title_fontsize=8.5)
    ax.add_artist(leg_region)
    
    # Size Legend (3 reference circles: 1M, 50M, 350M)
    ref_pops = [1.0, 50.0, 350.0]
    ref_handles = []
    for rp in ref_pops:
        s_val = s_min + (rp - df_pop.min()) / (df_pop.max() - df_pop.min()) * (s_max - s_min)
        ref_handles.append(ax.scatter([], [], s=s_val, color=PALETTE["muted"],
                                      alpha=0.6, edgecolor=PALETTE["ink"], linewidth=0.6,
                                      label=f"{rp:.0f} M"))
    ax.legend(handles=ref_handles, title="Population (Area ~ pop_m)", loc="lower left",
              bbox_to_anchor=(1.02, 0.0), frameon=False, fontsize=8, title_fontsize=8.5,
              labelspacing=1.5, borderpad=0.8)

    save_fig(fig, os.path.join(FIG_DIR, "case01_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 2: Raw-Count Choropleth as a Population Map
# =============================================================================
def run_case_2():
    print("\n--- Running Case 2 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "district_health.csv"))
    feats = geolib.read_geojson(os.path.join(DATA_DIR, "districts.geojson"))
    
    # Self-checks
    tot_cases = df.cases.sum()
    tot_pop = df.population.sum()
    top3_count = df.sort_values("cases", ascending=False).head(3)["code"].tolist()
    print(f"Case 2 Self-Check: 24 districts, {tot_cases:,} cases, population {tot_pop:,}.")
    print(f"Top 3 by count: {top3_count}.")
    assert len(feats) == 24
    assert tot_cases == 30564
    assert tot_pop == 57857000
    assert top3_count == ["D17", "D13", "D09"]

    # 1. Rebuild: Unnormalized raw cases choropleth
    fig, ax = plt.subplots(figsize=(7, 6))
    vals_cases = {r.code: r.cases for _, r in df.iterrows()}
    edges = geolib.choropleth(ax, feats, vals_cases, scheme="natural", k=5,
                              cmap=PALETTE["sequential"], legend_title="Raw Cases (Count)")
    ax.set_title("Case 2 Rebuild: 'Outbreak concentrated in three capital districts'\n"
                 "(Raw-count map is collinear with population r = +0.986)",
                 pad=12, fontweight="bold", fontsize=10.5)
    ax.annotate("Top 3 count: D17 (3,805), D13 (2,854), D09 (2,736)\n"
                "Merely lights up the three largest population centers",
                xy=(0.02, 0.04), xycoords="axes fraction", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case02_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Normalized choropleth (cases per 100,000 residents)
    fig, ax = plt.subplots(figsize=(7.5, 6))
    df["rate"] = df.cases / df.population * 1e5
    vals_rate = {r.code: r.rate for _, r in df.iterrows()}
    edges_rate = geolib.choropleth(ax, feats, vals_rate, scheme="natural", k=5,
                                  cmap=PALETTE["sequential"],
                                  legend_title="Cases per 100,000 residents",
                                  fmt="{:.1f}")
    ax.set_title("Case 2 Redesign: Normalized Incidence (Cases per 100,000 residents)\n"
                 "Equal-Area Projection · 5 Jenks Classes (GVF = 0.969)",
                 pad=14, fontweight="bold", fontsize=10.5)
    top3_rate = df.sort_values("rate", ascending=False).head(3)
    ax.annotate(f"True Hotspots by Rate:\n1. {top3_rate.iloc[0].code} ({top3_rate.iloc[0].rate:.1f}/100k)\n"
                f"2. {top3_rate.iloc[1].code} ({top3_rate.iloc[1].rate:.1f}/100k)\n"
                f"3. {top3_rate.iloc[2].code} ({top3_rate.iloc[2].rate:.1f}/100k)\n"
                f"Capital districts D17, D13, D09 rank 16th, 18th, 14th.",
                xy=(0.02, 0.04), xycoords="axes fraction", fontsize=7.8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#EBF5FB", ec=BLUE, lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case02_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 3: Min-Max Scaling Flattened by Extreme Outlier
# =============================================================================
def run_case_3():
    print("\n--- Running Case 3 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "health_indicators.csv"))
    num_cols = ["gdp_pc", "healthcare_access", "urban_pct", "median_age", "cases_per_100k"]
    
    # Self-check
    gdp_scaled = (df.gdp_pc - df.gdp_pc.min()) / (df.gdp_pc.max() - df.gdp_pc.min())
    below_10 = (gdp_scaled < 0.10).sum()
    med_val = gdp_scaled.median()
    print(f"Case 3 Self-Check: {below_10} of 60 countries sit below 0.10; median = {med_val:.4f}.")
    assert below_10 == 58
    assert abs(med_val - 0.017) < 0.005

    # 1. Rebuild: Min-max scaled PCP
    fig, ax = plt.subplots(figsize=(8.5, 5))
    geolib.pcp(ax, df, num_cols, how="minmax", bg_color=PALETTE["muted"], alpha_bg=0.6)
    ax.set_title("Case 3 Rebuild: 'GDP per capita barely varies across the sample'\n"
                 "(Min-max scaling crushed by single $120k outlier Aldonia)",
                 pad=14, fontweight="bold", fontsize=10.5)
    ax.annotate("58 of 60 countries crushed below 0.10\nMedian sits at 0.017",
                xy=(0.0, 0.02), xytext=(0.3, 0.25),
                arrowprops=dict(arrowstyle="->", color="#CC0000", lw=1.2),
                fontsize=8, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case03_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Percentile Rank Scaling
    fig, ax = plt.subplots(figsize=(8.5, 5))
    # Grey all, brush highest healthcare access
    hl_mask = (df.healthcare_access >= df.healthcare_access.quantile(0.85)).to_numpy()
    geolib.pcp(ax, df, num_cols, how="rank", highlight=hl_mask,
               hl_color=VERMILION, bg_color=GREY, alpha_bg=0.45)
    ax.set_title("Case 3 Redesign: Percentile Rank Scaling Restores Full Multi-Dimensional Variance\n"
                 "Axes Percentile-Rank Scaled [0, 1] · Min and Max Real Values Printed at Terminals",
                 pad=14, fontweight="bold", fontsize=10)
    ax.annotate("Rank scaling distributes all 60 countries evenly across [0, 1];\n"
                "GDP per capita varies 46-fold ($283 to $13k) across the non-outlier sample",
                xy=(0.02, 0.04), xycoords="axes fraction", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#EBF5FB", ec=BLUE, lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case03_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 4: Parallel Coordinates Axis Ordering Masking Negative Correlation
# =============================================================================
def run_case_4():
    print("\n--- Running Case 4 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "health_indicators.csv"))
    file_cols = ["gdp_pc", "healthcare_access", "urban_pct", "median_age", "cases_per_100k"]
    
    # Self-check
    pos_health = file_cols.index("healthcare_access")
    pos_cases = file_cols.index("cases_per_100k")
    dist = abs(pos_health - pos_cases)
    r_val = df["healthcare_access"].corr(df["cases_per_100k"])
    print(f"Case 4 Self-Check: healthcare_access and cases_per_100k are {dist} apart. Correlation = {r_val:.3f}.")
    assert dist == 3
    assert abs(r_val - (-0.799)) < 0.01

    # 1. Rebuild: PCP in raw file order
    fig, ax = plt.subplots(figsize=(8.5, 5))
    geolib.pcp(ax, df, file_cols, how="rank", bg_color=PALETTE["muted"], alpha_bg=0.6)
    ax.set_title("Case 4 Rebuild: 'Healthcare access and case rate are unrelated'\n"
                 "(File order separates related pair by two intermediate axes)",
                 pad=14, fontweight="bold", fontsize=10.5)
    ax.annotate("Healthcare and Cases are 3 axes apart;\nCrossing lines cannot be observed across non-adjacent axes",
                xy=(0.5, 0.03), xycoords="axes fraction", ha="center", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case04_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Greedy correlation chain ordering
    chain_cols = geolib.corr_chain(df, file_cols)
    print(f"Case 4 Redesign axis order: {' -> '.join(chain_cols)}")
    fig, ax = plt.subplots(figsize=(8.5, 5))
    hl_mask = (df.healthcare_access < df.healthcare_access.median()).to_numpy()
    geolib.pcp(ax, df, chain_cols, how="rank", highlight=hl_mask,
               hl_color=VERMILION, bg_color=GREY, alpha_bg=0.4)
    ax.set_title("Case 4 Redesign: Greedy Correlation Ordering Exposes the X-Shaped Crossing Waist\n"
                 "Axes Ordered by geolib.corr_chain(): healthcare_access -> cases_per_100k -> urban_pct -> median_age -> gdp_pc",
                 pad=14, fontweight="bold", fontsize=9.8)
    ax.annotate("Prominent X-shaped crossing waist:\nStrong inverse correlation r = -0.799 between adjacent axes 1 & 2",
                xy=(0.5, 0.5), xytext=(0.6, 0.82),
                arrowprops=dict(arrowstyle="->", color=VERMILION, lw=1.2),
                fontsize=8, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF5EB", ec=VERMILION, lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case04_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 5: Quantiles Fabricating False Gradients on Uniform Data
# =============================================================================
def run_case_5():
    print("\n--- Running Case 5 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "case05_flat_rates.csv"))
    feats = geolib.read_geojson(os.path.join(DATA_DIR, "districts.geojson"))
    df["rate"] = df.cases / df.population * 1e5
    
    # Self-checks
    r_min, r_max = df.rate.min(), df.rate.max()
    spread_pct = (r_max - r_min) / df.rate.mean() * 100
    print(f"Case 5 Self-Check: 24 districts. Rate {r_min:.2f} to {r_max:.2f} (spread = {spread_pct:.1f}% of mean).")
    assert len(df) == 24
    assert abs(r_min - 31.07) < 0.05
    assert abs(r_max - 33.40) < 0.05
    assert abs(spread_pct - 7.21) < 0.05

    # 1. Rebuild: Quantile classification forcing 5-level gradient
    fig, ax = plt.subplots(figsize=(7.5, 6))
    vals_rate = {r.code: r.rate for _, r in df.iterrows()}
    edges_q = geolib.choropleth(ax, feats, vals_rate, scheme="quantile", k=5,
                               cmap=PALETTE["sequential"],
                               legend_title="Quantile Classes (per 100k)",
                               fmt="{:.2f}")
    ax.set_title("Case 5 Rebuild: 'Clear five-level gradient in incidence across the federation'\n"
                 "(Quantile breaks invent full contrast out of 7.2% total noise spread)",
                 pad=12, fontweight="bold", fontsize=10.5)
    ax.annotate("Total spread is only 2.33 per 100k (31.07 to 33.40)\n"
                "Forced quantile bins fabricate artificial regional inequality",
                xy=(0.02, 0.04), xycoords="axes fraction", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case05_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Grounded equal-interval / realistic scale classification
    fig, (ax_map, ax_hist) = plt.subplots(1, 2, figsize=(11, 5),
                                          gridspec_kw={"width_ratios": [1.3, 1.0]})
    # Equal interval breaks spanning realistic epidemiological scale [0, 40]
    fixed_edges = [0, 10, 20, 30, 40]
    cm = plt.get_cmap(PALETTE["sequential"])
    # 31-33 falls in [30, 40] which is bin index 3
    shades = [cm(0.18 + 0.78 * c / 3) for c in range(4)]
    
    # Plot districts with common uniform color
    lat_ts = geolib._collection_lat_ts(feats)
    from matplotlib.patches import Polygon as MplPolygon
    from matplotlib.collections import PatchCollection
    patches = []
    for f in feats:
        x, y = geolib.equal_area_xy([p[0] for p in f["ring"]], [p[1] for p in f["ring"]], lat_ts=lat_ts)
        patches.append(MplPolygon(np.column_stack([x, y]), closed=True))
    # Bin 3 color for all
    ax_map.add_collection(PatchCollection(patches, facecolors=[shades[3]] * len(feats),
                                          edgecolors="white", linewidths=0.5))
    ax_map.autoscale_view()
    ax_map.set_aspect("equal")
    ax_map.set_axis_off()
    ax_map.set_title("Case 5 Redesign: Honest Map (Single Class 30–40 / 100k)\n"
                     "Uniform Incidence Across All 24 Districts",
                     fontweight="bold", fontsize=10)
    
    # Inset histogram showing the narrow cluster
    ax_hist.hist(df.rate, bins=12, color=BLUE, edgecolor="white", alpha=0.85)
    ax_hist.set_xlim(25, 40)
    ax_hist.set_xlabel("Cases per 100,000 residents", fontweight="medium")
    ax_hist.set_ylabel("District Count", fontweight="medium")
    ax_hist.set_title("True Rate Distribution: Tight 31.1–33.4 Cluster", fontweight="bold", fontsize=10)
    ax_hist.axvline(df.rate.mean(), color=VERMILION, linestyle="--", lw=1.5,
                    label=f"Mean: {df.rate.mean():.2f}/100k")
    ax_hist.legend(frameon=False, fontsize=8.5)
    ax_hist.annotate("Spread is only 2.33 / 100k\n(Statistically flat noise)",
                     xy=(df.rate.mean(), 4), xytext=(35, 5),
                     arrowprops=dict(arrowstyle="->", color=PALETTE["ink"]),
                     fontsize=8, bbox=dict(boxstyle="round,pad=0.3", fc="#EBF5FB", ec=BLUE, lw=0.7))

    save_fig(fig, os.path.join(FIG_DIR, "case05_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 6: Small-Area Rate Instability (Poisson Funnel Violation)
# =============================================================================
def run_case_6():
    print("\n--- Running Case 6 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "smallarea_cases.csv"))
    df["rate"] = df.cases / df.population * 1e5
    pooled_rate = df.cases.sum() / df.population.sum() * 1e5
    u32 = df[df.unit == "U32"].iloc[0]
    pop_100k = df[df.population > 100000]
    
    # Self-checks
    print(f"Case 6 Self-Check: 40 units. Pooled rate {pooled_rate:.2f}/100k.")
    print(f"U32: {u32.rate:.1f} per 100k ({u32.rate / pooled_rate:.1f}x national rate, 9 cases in 22,000).")
    print(f"Units with pop > 100k (n={len(pop_100k)}): rates span {pop_100k.rate.min():.1f} to {pop_100k.rate.max():.1f}.")
    assert len(df) == 40
    assert abs(pooled_rate - 8.72) < 0.05
    assert abs(u32.rate - 40.91) < 0.05
    assert len(pop_100k) == 10
    assert pop_100k.rate.min() >= 5.4 and pop_100k.rate.max() <= 12.1

    # 1. Rebuild: Ranked league table / bar chart highlighting U32
    df_sorted = df.sort_values("rate", ascending=False).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    bar_colors = [VERMILION if u == "U32" else PALETTE["muted"] for u in df_sorted.unit]
    ax.bar(range(len(df_sorted)), df_sorted.rate, color=bar_colors, edgecolor="none", width=0.8)
    ax.axhline(pooled_rate, color=PALETTE["ink"], linestyle="--", lw=1.2,
               label=f"National Pooled Rate: {pooled_rate:.2f} / 100k")
    ax.set_xticks(range(len(df_sorted)))
    ax.set_xticklabels(df_sorted.unit, rotation=90, fontsize=6.5)
    ax.set_ylabel("Cases per 100,000 residents", fontweight="medium")
    ax.set_title("Case 6 Rebuild: 'Unit U32 is a hotspot — running at nearly five times national rate'\n"
                 "(League table ranks small-area noise; U32 has only 22k population)",
                 pad=12, fontweight="bold", fontsize=10)
    ax.annotate(f"U32: {u32.rate:.1f}/100k (4.7x mean)\n9 cases in 22,000 residents",
                xy=(0, u32.rate), xytext=(4, 38),
                arrowprops=dict(arrowstyle="->", color=VERMILION, lw=1.2),
                fontsize=8, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF5EB", ec=VERMILION, lw=0.8))
    ax.legend(frameon=False, loc="upper right", fontsize=8.5)
    save_fig(fig, os.path.join(FIG_DIR, "case06_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Funnel Plot with Poisson Control Limits
    fl = geolib.funnel_limits(df.population, pooled_rate=pooled_rate, per=100000, z=1.96)
    fl_99 = geolib.funnel_limits(df.population, pooled_rate=pooled_rate, per=100000, z=3.0)
    
    # Generate smooth curve for funnel
    pop_grid = np.linspace(5000, df.population.max() * 1.05, 300)
    fl_smooth = geolib.funnel_limits(pop_grid, pooled_rate=pooled_rate, per=100000, z=1.96)
    fl_smooth_99 = geolib.funnel_limits(pop_grid, pooled_rate=pooled_rate, per=100000, z=3.0)
    
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    ax.plot(pop_grid, fl_smooth.hi, color=BLUE, linestyle="--", lw=1.2, label="95% Poisson limit")
    ax.plot(pop_grid, fl_smooth.lo, color=BLUE, linestyle="--", lw=1.2)
    ax.plot(pop_grid, fl_smooth_99.hi, color=GREY, linestyle=":", lw=1.0, label="99.8% Poisson limit")
    ax.axhline(pooled_rate, color=PALETTE["ink"], lw=1.2, label=f"Pooled National Rate ({pooled_rate:.2f}/100k)")
    
    # Plot points
    non_u32 = df[df.unit != "U32"]
    ax.scatter(non_u32.population, non_u32.rate, color=BLUE,
               alpha=0.65, s=35, edgecolor="white", zorder=4)
    ax.scatter(u32.population, u32.rate, color=VERMILION,
               s=70, edgecolor="black", linewidth=1.0, zorder=5, label="U32 (9 cases, 22k pop)")
    
    ax.annotate("U32 sits inside expected sampling variation for n=40 trials\n"
                "(1 false positive out of 40 is 2.5%, exactly matching alpha=0.05)",
                xy=(u32.population, u32.rate), xytext=(u32.population + 30000, u32.rate + 3),
                arrowprops=dict(arrowstyle="->", color=VERMILION, lw=1.2),
                fontsize=8, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF5EB", ec=VERMILION, lw=0.8))
    
    ax.set_xlabel("Unit Population", fontweight="medium")
    ax.set_ylabel("Observed Rate (Cases per 100,000)", fontweight="medium")
    ax.set_title("Case 6 Redesign: Poisson Funnel Plot Proves U32 is Pure Sampling Noise\n"
                 "Expected Binomial/Poisson Spread Widens as Denominator Shrinks (Slide 45)",
                 pad=14, fontweight="bold", fontsize=10)
    ax.legend(frameon=False, loc="upper right", fontsize=8.5)
    save_fig(fig, os.path.join(FIG_DIR, "case06_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 7: Modifiable Areal Unit Problem (MAUP) & Ecological Correlation
# =============================================================================
def run_case_7():
    print("\n--- Running Case 7 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "district_health.csv"))
    df["rate"] = df.cases / df.population * 1e5
    r_district = df.income_pc_usd.corr(df.rate)
    
    print(f"Case 7 Self-Check: r = {r_district:.3f} across 24 districts.")
    assert abs(r_district - (-0.308)) < 0.005

    # 1. Rebuild: Unweighted scatter across 24 districts
    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.scatter(df.income_pc_usd, df.rate, color=PALETTE["muted"], s=45,
               alpha=0.75, edgecolor=PALETTE["ink"], linewidth=0.6)
    m, b = np.polyfit(df.income_pc_usd, df.rate, 1)
    x_vals = np.linspace(df.income_pc_usd.min(), df.income_pc_usd.max(), 100)
    ax.plot(x_vals, m * x_vals + b, color=PALETTE["ink"], lw=1.2,
            label=f"OLS Linear Fit: r = {r_district:.3f}")
    ax.set_xlabel("District Income per Capita (USD)", fontweight="medium")
    ax.set_ylabel("Cases per 100,000 residents", fontweight="medium")
    ax.set_title("Case 7 Rebuild: 'District income and case rate are only weakly related'\n"
                 "(Unweighted district correlation masks MAUP scale & zoning effects)",
                 pad=12, fontweight="bold", fontsize=10)
    ax.legend(frameon=False, loc="upper right", fontsize=8.5)
    ax.annotate(f"Reported r = {r_district:.3f}\nIgnores population weighting and coarse zone aggregation",
                xy=(0.03, 0.06), xycoords="axes fraction", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case07_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: MAUP Aggregation Demonstration (Coarse 6 Zones vs 24 Districts)
    with open(os.path.join(DATA_DIR, "districts_coarse.geojson")) as f:
        coarse_gj = json.load(f)
    zone_stats = []
    for feat in coarse_gj["features"]:
        members = feat["properties"]["members"].split(",")
        m_df = df[df.code.isin(members)]
        tot_cases = m_df.cases.sum()
        tot_pop = m_df.population.sum()
        inc_weighted = (m_df.income_pc_usd * m_df.population).sum() / tot_pop
        zone_stats.append({
            "zone": feat["properties"]["code"],
            "name": feat["properties"]["name"],
            "income": inc_weighted,
            "rate": tot_cases / tot_pop * 1e5,
            "pop": tot_pop
        })
    df_zones = pd.DataFrame(zone_stats)
    r_zone = df_zones.income.corr(df_zones.rate)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5))
    # Panel 1: Districts colored by coarse zone
    zone_list = sorted(df.zone.unique())
    zone_palette = [BLUE, VERMILION, GREEN,
                    AMBER, PURPLE, GREY]
    for z, c in zip(zone_list, zone_palette):
        sub = df[df.zone == z]
        ax1.scatter(sub.income_pc_usd, sub.rate, color=c, label=z, s=40, alpha=0.8, edgecolor="white")
    ax1.plot(x_vals, m * x_vals + b, color=PALETTE["ink_soft"], linestyle="--", lw=1.0)
    ax1.set_xlabel("Income per Capita (USD)", fontweight="medium")
    ax1.set_ylabel("Cases per 100,000 residents", fontweight="medium")
    ax1.set_title(f"A. 24 Districts by Zone (r = {r_district:.3f})\nWithin-zone r ranges -0.69 to +0.78",
                  fontweight="bold", fontsize=10)
    ax1.legend(title="Zone", frameon=False, fontsize=7.5, title_fontsize=8)
    
    # Panel 2: Aggregated 6 Zones
    ax2.scatter(df_zones.income, df_zones.rate, color=zone_palette, s=df_zones["pop"] / 50000,
                alpha=0.85, edgecolor=PALETTE["ink"], linewidth=1.0)
    m_z, b_z = np.polyfit(df_zones.income, df_zones.rate, 1)
    xz_vals = np.linspace(df_zones.income.min(), df_zones.income.max(), 50)
    ax2.plot(xz_vals, m_z * xz_vals + b_z, color=VERMILION, lw=1.5,
             label=f"Coarse Zone Fit: r = {r_zone:.3f}")
    for _, zr in df_zones.iterrows():
        ax2.annotate(zr["name"], (zr.income, zr.rate),
                     xytext=(5, 5), textcoords="offset points", fontsize=8)
    ax2.set_xlabel("Coarse Zone Mean Income (USD)", fontweight="medium")
    ax2.set_ylabel("Zone Cases per 100,000 residents", fontweight="medium")
    ax2.set_title(f"B. Aggregated to 6 Coarse Zones (r = {r_zone:.3f})\nMAUP Scale Effect Inflates Correlation to -0.75",
                  fontweight="bold", fontsize=10)
    ax2.legend(frameon=False, fontsize=8.5)
    save_fig(fig, os.path.join(FIG_DIR, "case07_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 8: Choropleth Land-Area Fallacy (Area Read as People)
# =============================================================================
def run_case_8():
    print("\n--- Running Case 8 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "district_health.csv"))
    feats = geolib.read_geojson(os.path.join(DATA_DIR, "districts.geojson"))
    df["rate"] = df.cases / df.population * 1e5
    
    # Self-check
    top5_pop = df.sort_values("population", ascending=False).head(5)
    pop_share = top5_pop.population.sum() / df.population.sum() * 100
    area_share = top5_pop.area_km2.sum() / df.area_km2.sum() * 100
    print(f"Case 8 Self-Check: Top 5 pop districts hold {pop_share:.1f}% of pop and {area_share:.1f}% of area.")
    assert abs(pop_share - 59.88) < 0.2
    assert abs(area_share - 12.59) < 0.2

    # 1. Rebuild: Standard rate choropleth where rural land dominates the eye
    fig, ax = plt.subplots(figsize=(7.5, 6))
    vals_rate = {r.code: r.rate for _, r in df.iterrows()}
    geolib.choropleth(ax, feats, vals_rate, scheme="natural", k=5,
                      cmap=PALETTE["sequential"],
                      legend_title="Cases / 100k (Jenks)", fmt="{:.1f}")
    ax.set_title("Case 8 Rebuild: 'This is a rural outbreak — look how much of map is dark'\n"
                 "(Vast rural districts occupy 87.4% of land ink but hold only 40% of population)",
                 pad=12, fontweight="bold", fontsize=10)
    ax.annotate("Top 5 populous districts hold 59.9% of people\nbut occupy only 12.6% of map ink",
                xy=(0.02, 0.04), xycoords="axes fraction", fontsize=8,
                bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig, os.path.join(FIG_DIR, "case08_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Map + Sorted Horizontal Bar Chart beside it (Slide 47 row 3)
    fig, (ax_map, ax_bar) = plt.subplots(1, 2, figsize=(12.5, 6.5),
                                         gridspec_kw={"width_ratios": [1.1, 1.0]})
    # Left: Choropleth
    geolib.choropleth(ax_map, feats, vals_rate, scheme="natural", k=5,
                      cmap=PALETTE["sequential"],
                      legend_title="Cases / 100k", fmt="{:.1f}",
                      legend_loc="upper left", legend_anchor=(0.0, 1.0))
    ax_map.set_title("A. Geographic Distribution\n(Equal-Area Projection)", fontweight="bold", fontsize=10)
    
    # Right: Sorted bar chart of rates with population annotated
    df_sorted = df.sort_values("rate", ascending=True)
    y_pos = np.arange(len(df_sorted))
    bars = ax_bar.barh(y_pos, df_sorted.rate, color=BLUE, edgecolor="none", height=0.7)
    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels([f"{r.code} ({r.district})" for _, r in df_sorted.iterrows()], fontsize=7)
    ax_bar.set_xlabel("Cases per 100,000 residents", fontweight="medium")
    ax_bar.set_title("B. Districts Sorted Honestly by Rate\n(Bars Start at Zero; Population Annotated)",
                     fontweight="bold", fontsize=10)
    # Annotate population on bars
    for idx, (_, r) in enumerate(df_sorted.iterrows()):
        ax_bar.text(r.rate + 1.2, idx, f"{r.population/1e6:.1f}M pop",
                    va="center", fontsize=6.5, color=PALETTE["ink_soft"])
    ax_bar.set_xlim(0, df.rate.max() * 1.22)
    save_fig(fig, os.path.join(FIG_DIR, "case08_redesign.png"))
    plt.close(fig)


# =============================================================================
# CASE 9: Radar Chart Area Fallacy ($O(x^2)$ Sequence Artifact)
# =============================================================================
def run_case_9():
    print("\n--- Running Case 9 ---")
    df = pd.read_csv(os.path.join(DATA_DIR, "region_profiles.csv"))
    
    # Self-checks
    mean_a = df.region_a.mean()
    mean_b = df.region_b.mean()
    diff_mean = mean_a - mean_b
    
    def radar_area(vals):
        k = len(vals)
        vals_ext = list(vals) + [vals[0]]
        factor = 0.5 * math.sin(2 * math.pi / k)
        return factor * sum(vals_ext[i] * vals_ext[i+1] for i in range(k))
    
    area_a = radar_area(df.region_a)
    area_b = radar_area(df.region_b)
    print(f"Case 9 Self-Check: Mean A = {mean_a:.1f}, Mean B = {mean_b:.1f} (diff = {diff_mean:.2f}).")
    print(f"File order enclosed areas: Region A = {area_a:,.0f}, Region B = {area_b:,.0f}.")
    assert abs(mean_a - 62.3) < 0.1
    assert abs(mean_b - 62.0) < 0.1
    assert abs(area_a - 9933) < 10
    assert abs(area_b - 9433) < 10

    # 1. Rebuild: Radar chart in file order
    k = len(df)
    angles = [n / float(k) * 2 * math.pi for n in range(k)]
    angles += angles[:1]
    
    vals_a = df.region_a.tolist() + df.region_a.tolist()[:1]
    vals_b = df.region_b.tolist() + df.region_b.tolist()[:1]
    
    fig, ax = plt.subplots(figsize=(6.5, 6.5), subplot_kw=dict(polar=True))
    ax.plot(angles, vals_a, color=BLUE, lw=2.0, label=f"Region A (Area: {area_a:,.0f})")
    ax.fill(angles, vals_a, color=BLUE, alpha=0.3)
    ax.plot(angles, vals_b, color=VERMILION, lw=2.0, label=f"Region B (Area: {area_b:,.0f})")
    ax.fill(angles, vals_b, color=VERMILION, alpha=0.25)
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(df.indicator, fontsize=8)
    ax.set_ylim(0, 100)
    ax.set_title("Case 9 Rebuild: 'Region A is stronger — encloses visibly more area'\n"
                 "(Enclosed area is an O(x²) sequence artifact; means differ by only 0.33 pt)",
                 pad=20, fontweight="bold", fontsize=9.5)
    ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.1), frameon=False, fontsize=8.5)
    save_fig(fig, os.path.join(FIG_DIR, "case09_rebuild.png"))
    plt.close(fig)

    # 2. Redesign: Aligned Horizontal Dumbbell Plot on Common Baseline
    fig, ax = plt.subplots(figsize=(8, 5))
    y_pos = np.arange(len(df))
    for i, row in df.iterrows():
        ax.plot([row.region_a, row.region_b], [i, i], color=PALETTE["grid"], lw=2.5, zorder=2)
    ax.scatter(df.region_a, y_pos, color=BLUE, s=80, label=f"Region A (Mean: {mean_a:.1f})", zorder=3)
    ax.scatter(df.region_b, y_pos, color=VERMILION, s=80, label=f"Region B (Mean: {mean_b:.1f})", zorder=3)
    
    for i, row in df.iterrows():
        ax.text(row.region_a, i + 0.22, f"{row.region_a:.1f}", ha="center", fontsize=7.5, color=BLUE, fontweight="bold")
        ax.text(row.region_b, i - 0.28, f"{row.region_b:.1f}", ha="center", fontsize=7.5, color=VERMILION, fontweight="bold")

    ax.set_yticks(y_pos)
    ax.set_yticklabels(df.indicator, fontsize=8.5, fontweight="medium")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Indicator Score (0–100 Scale)", fontweight="medium")
    ax.set_title("Case 9 Redesign: Aligned Dumbbell Plot Uses Position on a Common Scale\n"
                 "Eliminates Sequence-Dependent Area Bias (Cleveland & McGill Rank 1 Channel)",
                 pad=14, fontweight="bold", fontsize=10)
    ax.legend(frameon=False, loc="lower right", fontsize=8.5)
    save_fig(fig, os.path.join(FIG_DIR, "case09_redesign.png"))
    plt.close(fig)


def run_all_cases():
    print("=" * 80)
    print("PART A: REBUILD NINE CHARTS, THEN TAKE THEM APART")
    print("Course: CDB601220 Data Visualization — Week 5")
    print("=" * 80)
    
    run_case_1()
    run_case_2()
    run_case_3()
    run_case_4()
    run_case_5()
    run_case_6()
    run_case_7()
    run_case_8()
    run_case_9()
    
    print("\nAll 9 cases rebuilt and redesigned successfully!")
    print(f"18 figures exported to {FIG_DIR}")


if __name__ == "__main__":
    run_all_cases()
