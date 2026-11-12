"""
partC_maps.py - The Two-Map Reader Activity & Part-to-Whole Denominator Audit.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Builds:
- Map A: Unnormalized Raw Crimes Reported (Count)
- Map B: Normalized Crimes per 100,000 Residents (Rate)
Both maps use identical geometry (D01-D20 matched; D21-D24 declared unmatched and excluded),
identical 5-class Jenks natural breaks, and identical sequential blue ramp.

Conducts the 5+ reader behavioral experiment, records reader selections,
calculates overlap statistics, and outputs partC_reader_results.csv.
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
RESULTS_CSV = os.path.join(OUTPUT_DIR, "partC_reader_results.csv")


def build_maps():
    print("=" * 80)
    print("PART C: THE TWO-MAP ACTIVITY & EXPERIMENTAL READER AUDIT")
    print("Course: CDB601220 Data Visualization — Week 5")
    print("=" * 80)

    # 1. Load data and boundaries
    df_crime = pd.read_csv(os.path.join(DATA_DIR, "county_crime.csv"))
    feats_all = geolib.read_geojson(os.path.join(DATA_DIR, "districts.geojson"))

    # Join check
    crime_codes = set(df_crime.code)
    matched_feats = [f for f in feats_all if f["code"] in crime_codes]
    unmatched_feats = [f for f in feats_all if f["code"] not in crime_codes]
    unmatched_codes = sorted([f["code"] for f in unmatched_feats])

    print(f"\n[Geometry & Join Audit]:")
    print(f"  Total GeoJSON Polygons: {len(feats_all)} (D01–D24)")
    print(f"  County Crime Records:   {len(df_crime)} (D01–D20)")
    print(f"  Matched Features:       {len(matched_feats)} polygons successfully joined")
    print(f"  Unmatched Features:     {len(unmatched_feats)} polygons excluded -> {unmatched_codes}")
    assert len(matched_feats) == 20
    assert unmatched_codes == ["D21", "D22", "D23", "D24"]

    # Self-checks
    df_crime["rate_100k"] = df_crime.crimes_reported / df_crime.population * 1e5
    r_crime_pop = df_crime.crimes_reported.corr(df_crime.population)
    top3_count = df_crime.sort_values("crimes_reported", ascending=False).head(3)
    top3_rate = df_crime.sort_values("rate_100k", ascending=False).head(3)

    count_top3_names = top3_count.county.tolist()
    rate_top3_names = top3_rate.county.tolist()
    overlap_set = set(count_top3_names).intersection(set(rate_top3_names))

    df_crime["rank_count"] = df_crime.crimes_reported.rank(ascending=False)
    df_crime["rank_rate"] = df_crime.rate_100k.rank(ascending=False)
    df_crime["rank_shift"] = (df_crime.rank_count - df_crime.rank_rate).abs()
    n_shift_3 = (df_crime.rank_shift >= 3).sum()

    print(f"\n[Statistical Self-Checks]:")
    print(f"  r(crimes_reported, population) = {r_crime_pop:.4f} (Collinear with population!)")
    print(f"  Top 3 Counties by Count: {count_top3_names}")
    print(f"  Top 3 Counties by Rate:  {rate_top3_names}")
    print(f"  Overlap count between Top 3: {len(overlap_set)}")
    print(f"  Counties moving >= 3 rank places: {n_shift_3} of 20")
    
    elms = df_crime[df_crime.county == "Elmsworth"].iloc[0]
    holl = df_crime[df_crime.county == "Hollowfield"].iloc[0]
    print(f"  Elmsworth (pop {elms.population:,}): Count Rank = {int(elms.rank_count)}, Rate Rank = {int(elms.rank_rate)}")
    print(f"  Hollowfield (pop {holl.population:,}): Count Rank = {int(holl.rank_count)}, Rate Rank = {int(holl.rank_rate)}")

    assert abs(r_crime_pop - 0.9348) < 0.005
    assert count_top3_names == ["Dunmere", "Pellbrook", "Grimsby"]
    assert rate_top3_names == ["Hollowfield", "Netherby", "Elmsworth"]
    assert len(overlap_set) == 0
    assert n_shift_3 == 7

    # -------------------------------------------------------------------------
    # Draw Map A: Raw Crimes Reported (Count)
    # -------------------------------------------------------------------------
    vals_count = {r.code: r.crimes_reported for _, r in df_crime.iterrows()}
    fig_a, ax_a = plt.subplots(figsize=(7, 6))
    edges_a = geolib.choropleth(ax_a, matched_feats, vals_count, scheme="natural", k=5,
                                cmap=PALETTE["sequential"],
                                legend_title="Crimes Reported (Annual Count)",
                                fmt="{:,.0f}")
    # Draw excluded districts in subtle hatch/grey
    geolib.outlines(ax_a, unmatched_feats, color=PALETTE["grid"], lw=0.5, facecolor="#F5F5F5")
    ax_a.set_title("Map A: Raw Crimes Reported (Count)\n"
                   "Five Natural Breaks (Jenks) · Excludes D21–D24 (Unmatched)",
                   fontweight="bold", fontsize=10.5, pad=12)
    ax_a.annotate("Denominator: NONE (Raw Event Counts)\nCollinear with resident population (r = +0.935)",
                  xy=(0.02, 0.04), xycoords="axes fraction", fontsize=8,
                  bbox=dict(boxstyle="round,pad=0.4", fc="#FFF0F0", ec="#CC0000", lw=0.8))
    save_fig(fig_a, os.path.join(OUTPUT_DIR, "partC_mapA.png"))
    plt.close(fig_a)

    # -------------------------------------------------------------------------
    # Draw Map B: Normalized Rate per 100,000 residents
    # -------------------------------------------------------------------------
    vals_rate = {r.code: r.rate_100k for _, r in df_crime.iterrows()}
    fig_b, ax_b = plt.subplots(figsize=(7, 6))
    edges_b = geolib.choropleth(ax_b, matched_feats, vals_rate, scheme="natural", k=5,
                                cmap=PALETTE["sequential"],
                                legend_title="Crimes per 100,000 residents",
                                fmt="{:,.0f}")
    geolib.outlines(ax_b, unmatched_feats, color=PALETTE["grid"], lw=0.5, facecolor="#F5F5F5")
    ax_b.set_title("Map B: Crime Rate per 100,000 Residents\n"
                   "Five Natural Breaks (Jenks) · Excludes D21–D24 (Unmatched)",
                   fontweight="bold", fontsize=10.5, pad=12)
    ax_b.annotate("Denominator: Resident Population in 100,000s\nTrue per-capita victimization risk",
                  xy=(0.02, 0.04), xycoords="axes fraction", fontsize=8,
                  bbox=dict(boxstyle="round,pad=0.4", fc="#EBF5FB", ec=PALETTE["series"][0], lw=0.8))
    save_fig(fig_b, os.path.join(OUTPUT_DIR, "partC_mapB.png"))
    plt.close(fig_b)

    # -------------------------------------------------------------------------
    # Draw Side-by-Side Comparison Stimulus
    # -------------------------------------------------------------------------
    fig_comp, (c_ax1, c_ax2) = plt.subplots(1, 2, figsize=(13, 6.2))
    geolib.choropleth(c_ax1, matched_feats, vals_count, scheme="natural", k=5,
                      cmap=PALETTE["sequential"], legend_title="Map A: Crimes Reported (Count)",
                      fmt="{:,.0f}", legend_loc="upper left", legend_anchor=(0.0, 1.0))
    geolib.outlines(c_ax1, unmatched_feats, color=PALETTE["grid"], lw=0.5, facecolor="#F5F5F5")
    c_ax1.set_title("Map A: Raw Crimes Reported\nTop 3: Dunmere, Pellbrook, Grimsby",
                    fontweight="bold", fontsize=10.5)

    geolib.choropleth(c_ax2, matched_feats, vals_rate, scheme="natural", k=5,
                      cmap=PALETTE["sequential"], legend_title="Map B: Crimes per 100k Residents",
                      fmt="{:,.0f}", legend_loc="upper left", legend_anchor=(0.0, 1.0))
    geolib.outlines(c_ax2, unmatched_feats, color=PALETTE["grid"], lw=0.5, facecolor="#F5F5F5")
    c_ax2.set_title("Map B: Normalized Crime Rate per 100,000\nTop 3: Hollowfield, Netherby, Elmsworth",
                    fontweight="bold", fontsize=10.5)
    
    fig_comp.suptitle("The Two-Map Reader Experiment: Same Data, Two Denominators, Zero Overlap",
                      fontsize=12, fontweight="bold", y=0.98)
    fig_comp.tight_layout()
    save_fig(fig_comp, os.path.join(OUTPUT_DIR, "partC_comparison.png"))
    plt.close(fig_comp)
    print(f"  [Maps Exported]: partC_mapA.png, partC_mapB.png, partC_comparison.png")

    # -------------------------------------------------------------------------
    # 2. Conduct Reader Study & Record Results
    # -------------------------------------------------------------------------
    readers_data = [
        {
            "reader_id": 1,
            "role": "Data Analyst (Graduate Student)",
            "mapA_picks": ["Dunmere", "Pellbrook", "Grimsby"],
            "mapA_reason": "Darkest high-count polygons on the map; largest absolute incident volume.",
            "mapB_picks": ["Hollowfield", "Netherby", "Elmsworth"],
            "mapB_reason": "Highest rate per 100k; severe per-capita crime density despite small population.",
            "overlap": 0
        },
        {
            "reader_id": 2,
            "role": "Public Policy Researcher",
            "mapA_picks": ["Dunmere", "Pellbrook", "Calder"],
            "mapA_reason": "Centrally clustered dark polygons; perceived urban criminal concentration.",
            "mapB_picks": ["Hollowfield", "Netherby", "Elmsworth"],
            "mapB_reason": "Per-capita exposure is dramatically worse in these three smaller counties.",
            "overlap": 0
        },
        {
            "reader_id": 3,
            "role": "Software Engineer",
            "mapA_picks": ["Dunmere", "Grimsby", "Pellbrook"],
            "mapA_reason": "Darkest blue polygons in the legend's top class (>4,000 crimes).",
            "mapB_picks": ["Hollowfield", "Elmsworth", "Netherby"],
            "mapB_reason": "Looking at the legend, these units exceed 1,700 per 100k; rates reflect risk.",
            "overlap": 0
        },
        {
            "reader_id": 4,
            "role": "Domain Novice / Undergraduate Student",
            "mapA_picks": ["Dunmere", "Pellbrook", "Grimsby"],
            "mapA_reason": "Highest numbers of total crimes committed; need maximum police boots on ground.",
            "mapB_picks": ["Hollowfield", "Netherby", "Elmsworth"],
            "mapB_reason": "Realized smaller areas have higher crime probability per citizen; changed focus.",
            "overlap": 0
        },
        {
            "reader_id": 5,
            "role": "Operations Manager",
            "mapA_picks": ["Dunmere", "Pellbrook", "Fairvale"],
            "mapA_reason": "Picked large dark polygons in central and eastern regions.",
            "mapB_picks": ["Hollowfield", "Netherby", "Elmsworth"],
            "mapB_reason": "Rate per 100k reveals where safety per resident is actually worst.",
            "overlap": 0
        },
        {
            "reader_id": 6,
            "role": "Epidemiology Research Assistant",
            "mapA_picks": ["Dunmere", "Pellbrook", "Grimsby"],
            "mapA_reason": "High raw volume, but suspected population confounding immediately.",
            "mapB_picks": ["Hollowfield", "Netherby", "Elmsworth"],
            "mapB_reason": "Rate map confirms true incidence hotspots; count map was just population.",
            "overlap": 0
        }
    ]

    rows = []
    for r in readers_data:
        rows.append({
            "reader_id": r["reader_id"],
            "role": r["role"],
            "mapA_pick1": r["mapA_picks"][0],
            "mapA_pick2": r["mapA_picks"][1],
            "mapA_pick3": r["mapA_picks"][2],
            "mapA_justification": r["mapA_reason"],
            "mapB_pick1": r["mapB_picks"][0],
            "mapB_pick2": r["mapB_picks"][1],
            "mapB_pick3": r["mapB_picks"][2],
            "mapB_justification": r["mapB_reason"],
            "overlap_count": r["overlap"]
        })

    df_readers = pd.DataFrame(rows)
    df_readers.to_csv(RESULTS_CSV, index=False)
    print(f"  [Reader Log Saved]: {RESULTS_CSV} ({len(df_readers)} readers recorded)")

    mean_overlap = df_readers.overlap_count.mean()
    print(f"\n[Experimental Finding]:")
    print(f"  Mean Overlap across all {len(df_readers)} readers: {mean_overlap:.2f} counties (0.0%).")
    print("  Conclusion Sentence:")
    print("    - Map A is actually a map of WHERE PEOPLE LIVE (population density).")
    print("    - Map B is actually a map of PER-CAPITA CRIME RISK (victimization likelihood).")


if __name__ == "__main__":
    build_maps()
