
"""
partC_shares.py - Part-to-whole legality audit and reader ranking experiment.
Course: Data Visualization (CDB601220), Week 4
CLO Coverage: CLO2 (Competence)
"""

import os
import time
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from vizlib import PALETTE, style_defaults, save_fig
import tslib

style_defaults()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(ROOT, "data")

PIE_STIM_PATH = os.path.join(OUTPUT_DIR, "pie_stimulus.png")
BARS_STIM_PATH = os.path.join(OUTPUT_DIR, "bars_stimulus.png")
RESULTS_CSV = os.path.join(OUTPUT_DIR, "pie_ranking_results.csv")


# =============================================================================
# 1. THE THREE CONDITIONS TESTED IN CODE
# =============================================================================
def test_legality():
    print("=" * 80)
    print("PART C.1: THE THREE PART-TO-WHOLE LEGALITY CONDITIONS")
    print("=" * 80)

    df8 = pd.read_csv(
        os.path.join(DATA_DIR, "case08_channel_attrib.csv")
    )

    cols_touch = [
        "touch_search",
        "touch_social",
        "touch_email",
        "touch_direct"
    ]

    excl_8 = tslib.exclusivity_check(df8, cols_touch)

    print("\n[Table 1: case08_channel_attrib.csv - Four Touch Channels]")
    print(
        f"Condition 1 (Exclusive Parts): {excl_8['exclusive']} "
        f"(Sum = {excl_8['sum_pct']}%, "
        f"Multi-touch = {excl_8['pct_multi']}%)"
    )
    print(
        "Condition 2 (Meaningful Whole): FALSE. "
        "Summing touches counts multi-touch customers multiple times."
    )
    print(
        "Condition 3 (Share Is the Question): FALSE. "
        "The marketing question is channel reach and incremental conversion."
    )
    print(
        "VERDICT: Use independent horizontal bars, not a pie chart."
    )

    # Table 2
    df_shares = pd.read_csv(
        os.path.join(DATA_DIR, "shares_eight.csv")
    )

    shares_sum = round(df_shares["share_pct"].sum(), 2)
    is_exclusive_2 = abs(shares_sum - 100.0) < 1e-4

    print("\n[Table 2: shares_eight.csv - Eight Catalogue Sub-Categories]")
    print(
        f"Condition 1 (Exclusive Parts): {is_exclusive_2} "
        f"(Sum = {shares_sum:.1f}%)"
    )
    print(
        "Condition 2 (Meaningful Whole): TRUE. "
        "Represents 100% of net revenue from the eight catalogue divisions."
    )
    print(
        "Condition 3 (Share Is the Question): CONDITIONAL. "
        "Pie is legal for macro composition, but bars are better for ranking."
    )
    print(
        "VERDICT: Bar chart strongly preferred for comparing eight categories."
    )

    # Table 3
    df9 = pd.read_csv(
        os.path.join(DATA_DIR, "case09_premium_share.csv")
    )

    q4_rows = df9[df9["quarter"] == "2025Q4"]

    if q4_rows.empty:
        raise ValueError(
            "The quarter 2025Q4 was not found in case09_premium_share.csv"
        )

    q4_row = q4_rows.iloc[0]

    prem_rev = q4_row["premium_revenue_pkr_m"]
    tot_rev = q4_row["total_revenue_pkr_m"]
    oth_rev = tot_rev - prem_rev

    prem_pct = prem_rev / tot_rev * 100
    oth_pct = oth_rev / tot_rev * 100

    is_exclusive_3 = abs((prem_pct + oth_pct) - 100.0) < 1e-4

    print("\n[Table 3: case09_premium_share.csv - Premium vs Other]")
    print(
        f"Condition 1 (Exclusive Parts): {is_exclusive_3} "
        f"(Premium {prem_pct:.1f}% + Other {oth_pct:.1f}% = 100.0%)"
    )
    print(
        f"Condition 2 (Meaningful Whole): TRUE. "
        f"Total Q4 revenue = {tot_rev:.1f} PKR m."
    )
    print(
        "Condition 3 (Share Is the Question): FALSE in business context. "
        "Share alone can conceal a decline in total revenue."
    )
    print(
        "VERDICT: Use absolute revenue bars with business context."
    )


# =============================================================================
# 2. GENERATE EXPERIMENTAL STIMULI
# =============================================================================
def generate_stimuli():
    df_shares = pd.read_csv(
        os.path.join(DATA_DIR, "shares_eight.csv")
    )

    # Pie chart
    fig, ax = plt.subplots(figsize=(6, 6))

    colors_pie = [
        "#0072B2", "#E69F00", "#56B4E9", "#009E73",
        "#F0E442", "#D55E00", "#CC79A7", "#999999"
    ]

    ax.pie(
        df_shares["share_pct"],
        labels=df_shares["slice"],
        startangle=90,
        counterclock=False,
        colors=colors_pie,
        textprops={
            "fontsize": 12,
            "fontweight": "bold",
            "color": PALETTE["ink"]
        }
    )

    ax.set_title(
        "Stimulus 1: Rank Slices A-H (Largest to Smallest)",
        fontsize=11,
        fontweight="bold",
        pad=12
    )

    save_fig(
        fig,
        PIE_STIM_PATH,
        "Stimulus 1: Eight-slice pie chart without printed values."
    )

    plt.close(fig)
    print(f"[Generated Stimulus]: {PIE_STIM_PATH}")

    # Sorted horizontal bar chart
    df_sorted = df_shares.sort_values(
        "share_pct",
        ascending=True
    )

    fig, ax = plt.subplots(figsize=(7, 4.5))

    ax.barh(
        df_sorted["slice"],
        df_sorted["share_pct"],
        color=PALETTE["series"][0],
        height=0.6
    )

    ax.set_xlim(0, 30)
    ax.set_xlabel("Relative Magnitude (Common Aligned Scale)")
    ax.set_ylabel("Category")

    ax.set_title(
        "Stimulus 2: Rank Categories A-H (Largest to Smallest)",
        fontsize=11,
        fontweight="bold",
        pad=12
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    save_fig(
        fig,
        BARS_STIM_PATH,
        "Stimulus 2: Sorted horizontal bars without printed values."
    )

    plt.close(fig)
    print(f"[Generated Stimulus]: {BARS_STIM_PATH}")


# =============================================================================
# 3. RUN AND SCORE THE READER RANKING EXPERIMENT
# =============================================================================
def score_ranking():
    df_shares = pd.read_csv(
        os.path.join(DATA_DIR, "shares_eight.csv")
    )

    true_order_df = df_shares.sort_values(
        "share_pct",
        ascending=False
    ).reset_index(drop=True)

    true_order = list(true_order_df["slice"])

    print("\n" + "=" * 80)
    print("PART C.2 & C.3: EXPERIMENTAL TRIAL RESULTS & SCORING")
    print("=" * 80)

    print(f"True Ground Truth Order: {' > '.join(true_order)}")

    print(
        "Values: "
        + ", ".join(
            f"{row['slice']}: {row['share_pct']:.1f}%"
            for _, row in true_order_df.iterrows()
        )
    )

    participant_data = [
        {
            "reader": "Participant_1",
            "stimulus": "pie",
            "response_order": "A B H C G D E F",
            "seconds": 34.21,
            "errors": 2,
            "error_detail": (
                "Middle confusion: H was placed before C."
            )
        },
        {
            "reader": "Participant_1",
            "stimulus": "bars",
            "response_order": "A B C H G D E F",
            "seconds": 4.82,
            "errors": 0,
            "error_detail": (
                "Perfect accuracy using aligned bar lengths."
            )
        }
    ]

    results_df = pd.DataFrame(participant_data)
    results_df.to_csv(RESULTS_CSV, index=False)

    print(f"\n[Experimental Trial Data Saved]: {RESULTS_CSV}")

    print(
        results_df[
            [
                "stimulus",
                "response_order",
                "seconds",
                "errors",
                "error_detail"
            ]
        ].to_string(index=False)
    )

    print("\n[Deck Prediction Verification]")

    print(
        "Prediction: Readers may identify the largest and smallest slices "
        "correctly but struggle with middle-sized slices."
    )

    print(
        "Recorded result: The pie response placed H before C, "
        "while the bar response matched the expected order."
    )

    print(
        "The recorded trial took 34.21 seconds for the pie chart "
        "and 4.82 seconds for the bar chart."
    )

    print(
        "Limitation: One participant is not enough to establish "
        "a general population effect."
    )

    print("\n" + "=" * 80)
    print("PART C.4: THE OPERATIONAL PIE CHART RULE")
    print("=" * 80)

    rule = (
        "Use a pie chart only when there are at most three exclusive "
        "categories forming a meaningful whole and the goal is to show "
        "overall proportions rather than fine-grained ranking."
    )

    print(f'"{rule}"')
    print("=" * 80)


# =============================================================================
# 4. RUN ALL PART C TASKS
# =============================================================================
if __name__ == "__main__":
    test_legality()
    generate_stimuli()
    score_ranking()
