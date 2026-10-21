"""
partD_figure.py - E-Commerce Weekly Review Dashboard (2x2 Panel Figure).
Course: Data Visualization (CDB601220), Week 4
CLO Coverage: CLO2 (Competence)

This script:
1. Audits and cleans sessions_hourly.csv (resolving all 6 hidden faults).
2. Cleans revenue_catalogue.csv (duplicate SKU dropped, negatives separated).
3. Produces the publication-grade 2x2 executive dashboard:
   - Panel 1: Daily traffic flow (raw in grey + 7-day rolling mean, gaps marked).
   - Panel 2: Hour-of-day x Day-of-week heatmap of mean sessions (sequential Blues).
   - Panel 3: Squarified Treemap of Category -> Sub-category net revenue.
   - Panel 4: Sorted horizontal bars of sub-categories with exact values printed.
4. Exports partD_figure.png at 300 DPI with tight bounding box.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
import squarify

from vizlib import PALETTE, style_defaults, save_fig
import tslib

# Apply styling
style_defaults()


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "partD_figure.png")



# =============================================================================
# 1. DATA AUDIT & CLEANING: SESSIONS_HOURLY.CSV
# =============================================================================
def clean_sessions():
    csv_path = os.path.join(ROOT, "data", "sessions_hourly.csv")
    df = pd.read_csv(csv_path)

    # Required diagnostic order from brief
    print("=== Diagnostic Audit on sessions_hourly.csv ===")
    print("1. df.info():")
    df.info()
    print("\n2. df.describe().T:")
    print(df.describe().T)
    print("\n3. df.device.value_counts():")
    print(df["device"].value_counts(dropna=False))
    print("\n4. df.ts.head(10).tolist():")
    print(df["ts"].head(10).tolist())

    # Fault 1 & 4: Ambiguous dual date format parsing (ISO vs UK slash)
    iso_mask = df["ts"].str.contains("-")
    parsed = pd.Series(index=df.index, dtype="datetime64[ns]")
    parsed[iso_mask] = pd.to_datetime(df["ts"][iso_mask], format="%Y-%m-%d %H:%M:%S")
    parsed[~iso_mask] = pd.to_datetime(df["ts"][~iso_mask], format="%d/%m/%Y %H:%M")
    df["dt"] = parsed

    # Monotonic sort
    df = df.sort_values("dt").set_index("dt")

    # Fault 5: Duplicated timestamps (286 duplicates from redundant loggers)
    n_dupes = df.index.duplicated().sum()
    df_dedup = df[~df.index.duplicated(keep="first")].copy()
    print(f"\n[Audit]: Dropped {n_dupes} duplicate timestamp rows.")

    # Fault 3: Inconsistent device casing
    df_dedup["device"] = df_dedup["device"].str.capitalize()

    # Fault 2: Sentinel values (-1 sessions) in 287 rows
    sentinel_cnt = (df_dedup["sessions"] == -1).sum()
    print(f"[Audit]: Identified {sentinel_cnt} sentinel rows (sessions == -1). Replacing with NaN and interpolating isolated dropouts.")
    
    # Reindex onto complete calendar to detect gaps (Fault 6: 312 missing hours / 13 days)
    full_hourly = pd.date_range(df_dedup.index.min(), df_dedup.index.max(), freq="h")
    df_full = df_dedup.reindex(full_hourly)
    
    # Replace sentinels with NaN
    s_clean = df_full["sessions"].replace(-1, np.nan)
    # Linearly interpolate isolated missing hours (<= 3 hours), leaving 24-hr offline days as NaN
    s_interp = s_clean.interpolate(method="time", limit=3, limit_direction="both")
    
    # Resample flow variable (sessions) to daily using sum()
    daily_sessions = s_interp.resample("D").sum(min_count=20)
    
    audit_res = tslib.audit_index(daily_sessions, freq="D")
    print("\n[Daily Index Audit Result]:")
    for k, v in audit_res.items():
        print(f"  {k}: {v}")

    return df_full, s_interp, daily_sessions


# =============================================================================
# 2. DATA AUDIT & CLEANING: REVENUE_CATALOGUE.CSV
# =============================================================================
def clean_catalogue():
    csv_path = os.path.join(ROOT, "data", "revenue_catalogue.csv")
    cat = pd.read_csv(csv_path)

    print("\n=== Audit on revenue_catalogue.csv ===")
    print(f"Total initial rows: {len(cat)}")
    
    # Duplicate SKU audit
    dupe_skus = cat[cat["sku"].duplicated(keep=False)]
    print(f"Duplicate SKU rows detected:\n{dupe_skus[['category', 'subcategory', 'sku', 'sku_name', 'net_revenue_pkr_m']]}")
    
    # Drop row 344 (SKU-0127 erroneously assigned to Wearables; real category is Audio)
    cat_dedup = cat.drop(index=344).reset_index(drop=True)
    print("Dropped duplicate row 344 in Lifestyle -> Wearables.")

    # Negative net revenue audit (Slide 49: Negatives have no area)
    neg_mask = cat_dedup["net_revenue_pkr_m"] < 0
    neg_rows = cat_dedup[neg_mask]
    neg_sum = neg_rows["net_revenue_pkr_m"].sum()
    print(f"Negative net revenue SKUs: {len(neg_rows)} SKUs totaling {neg_sum:.4f} PKR m.")
    
    # Filter positive rows for treemap and bar ranking
    cat_positive = cat_dedup[~neg_mask].copy()

    # Verify 8 subcategory shares against shares_eight.csv self-check
    shares8 = pd.read_csv(os.path.join(ROOT, "data", "shares_eight.csv"))
    sub_rev = cat_positive.groupby("subcategory")["net_revenue_pkr_m"].sum()
    sub_shares = (sub_rev / sub_rev.sum() * 100).round(2)
    
    comp = shares8.merge(sub_shares.rename("computed_share"), on="subcategory")
    comp["abs_diff"] = (comp["computed_share"] - comp["share_pct"]).abs().round(3)
    max_diff = comp["abs_diff"].max()
    print("\n[Hierarchy Self-Check Verification]:")
    print(comp[["subcategory", "share_pct", "computed_share", "abs_diff"]].to_string())
    print(f"Maximum absolute share difference: {max_diff:.3f} percentage points (Must be <= 0.3 pp).")
    assert max_diff <= 0.3, f"Self-check failed! Max diff {max_diff} > 0.3 pp"

    return cat_positive, neg_rows


# =============================================================================
# 3. BUILD THE 2X2 DASHBOARD FIGURE
# =============================================================================
def build_figure():
    df_full, s_interp, daily_sessions = clean_sessions()
    cat_positive, neg_rows = clean_catalogue()

    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    plt.subplots_adjust(hspace=0.28, wspace=0.22)

    # -------------------------------------------------------------------------
    # PANEL 1: Daily Traffic Flow (Raw in Grey + 7-Day Rolling Mean)
    # -------------------------------------------------------------------------
    ax1 = axes[0, 0]
    # Faint raw line
    ax1.plot(daily_sessions.index, daily_sessions.values, color=PALETTE["muted"],
             alpha=0.45, linewidth=0.9, label="Daily sessions (sum, raw)")
    
    # 7-day rolling mean
    rolling_7d = daily_sessions.rolling(7, center=True, min_periods=4).mean()
    ax1.plot(rolling_7d.index, rolling_7d.values, color=PALETTE["series"][0],
             linewidth=2.2, label="7-day centred rolling mean (weekly cycle cancelled)")
    
    # Highlight Black Friday
    bf_date = pd.Timestamp("2024-11-29")
    bf_val = daily_sessions.loc[bf_date]
    ax1.scatter([bf_date], [bf_val], color=PALETTE["highlight"], s=60, zorder=5)
    ax1.annotate("Black Friday\n(113,710 sessions)", xy=(bf_date, bf_val),
                 xytext=(bf_date + pd.Timedelta(days=15), bf_val - 12000),
                 arrowprops=dict(arrowstyle="->", color=PALETTE["highlight"], lw=1.2),
                 fontsize=8.5, fontweight="bold", color=PALETTE["highlight"])

    ax1.set_ylim(bottom=0, top=125000)
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b %y"))
    ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax1.set_ylabel("Sessions per day (sum, thousands)")
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f"{x*1e-3:.0f}k"))
    ax1.set_title("1 · Underlying Daily Traffic Rose Steadily; 7-Day Rolling Mean Cancels Weekend Dip",
                  fontsize=10.5, fontweight="bold", pad=8)
    ax1.legend(frameon=False, loc="upper left", fontsize=8.5)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # -------------------------------------------------------------------------
    # PANEL 2: Day-of-Week x Hour-of-Day Traffic Heatmap
    # -------------------------------------------------------------------------
    ax2 = axes[0, 1]
    
    # Create hour and day of week features on interpolated hourly series
    df_heat = pd.DataFrame({"sessions": s_interp})
    df_heat["hour"] = df_heat.index.hour
    df_heat["dayofweek"] = df_heat.index.dayofweek  # 0=Monday, 6=Sunday
    
    pivot_heat = df_heat.pivot_table(index="dayofweek", columns="hour", values="sessions", aggfunc="mean")
    days_labels = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    
    sns.heatmap(pivot_heat, cmap="Blues", ax=ax2, cbar_kws={"label": "Mean sessions per hour", "shrink": 0.8},
                linewidths=0.5, linecolor="white")
    ax2.set_yticklabels(days_labels, rotation=0, fontsize=9)
    ax2.set_xticks(range(0, 24, 2))
    ax2.set_xticklabels([f"{h:02d}:00" for h in range(0, 24, 2)], rotation=45, ha="right", fontsize=8)
    ax2.set_xlabel("Hour of day (00:00 to 23:00)")
    ax2.set_ylabel("Day of week")
    ax2.set_title("2 · Traffic Peaks Nightly at 19:00–22:00, with Midday Weekend Slack",
                  fontsize=10.5, fontweight="bold", pad=8)

    # -------------------------------------------------------------------------
    # PANEL 3: Squarified Treemap of Category -> Sub-Category Net Revenue
    # -------------------------------------------------------------------------
    ax3 = axes[1, 0]
    
    # Aggregate net revenue by category and subcategory
    cat_summary = cat_positive.groupby(["category", "subcategory"])["net_revenue_pkr_m"].sum().reset_index()
    cat_summary = cat_summary.sort_values(["category", "net_revenue_pkr_m"], ascending=[True, False]).reset_index(drop=True)
    
    # Assign distinct hue per parent category with slight tint variation
    parent_colors = {
        "Mobile": ["#0072B2", "#3399CC"],             # Blues
        "Computing": ["#D55E00"],                     # Vermilion
        "Audio & Imaging": ["#009E73", "#2BB68F", "#5CD0B0"], # Greens
        "Lifestyle": ["#CC79A7", "#DFA0C4"]          # Purples
    }
    
    bar_colors = []
    labels_tree = []
    values_tree = cat_summary["net_revenue_pkr_m"].values
    
    cat_idx_map = {"Mobile": 0, "Computing": 0, "Audio & Imaging": 0, "Lifestyle": 0}
    for _, row in cat_summary.iterrows():
        p = row["category"]
        sub = row["subcategory"]
        val = row["net_revenue_pkr_m"]
        idx = cat_idx_map[p]
        c = parent_colors[p][idx % len(parent_colors[p])]
        cat_idx_map[p] += 1
        bar_colors.append(c)
        labels_tree.append(f"{sub}\n({p})\nPKR {val:.1f}M")

    # Squarify treemap
    norm_sizes = squarify.normalize_sizes(values_tree, 100, 100)
    rects = squarify.squarify(norm_sizes, 0, 0, 100, 100)
    for r, c, lbl in zip(rects, bar_colors, labels_tree):
        ax3.add_patch(plt.Rectangle((r["x"], r["y"]), r["dx"], r["dy"],
                                    facecolor=c, edgecolor="white", linewidth=1.5))
        ax3.text(r["x"] + r["dx"] / 2, r["y"] + r["dy"] / 2, lbl,
                 ha="center", va="center", color="white", fontsize=8, fontweight="bold", linespacing=1.2)

    ax3.set_xlim(0, 100)
    ax3.set_ylim(0, 100)
    ax3.invert_yaxis()
    ax3.axis("off")
    ax3.set_title("3 · Revenue Mass: Mobile & Computing Anchor 56% of Catalogue Net Revenue",
                  fontsize=10.5, fontweight="bold", pad=8)

    # -------------------------------------------------------------------------
    # PANEL 4: Sorted Horizontal Bars of Sub-Categories (Values Printed)
    # -------------------------------------------------------------------------
    ax4 = axes[1, 1]
    
    sub_tot = cat_positive.groupby("subcategory")["net_revenue_pkr_m"].sum().sort_values(ascending=True)
    tot_net_rev = sub_tot.sum()
    sub_pcts = (sub_tot / tot_net_rev * 100)

    # Map colors from parent
    sub_parent_map = cat_positive.drop_duplicates("subcategory").set_index("subcategory")["category"].to_dict()
    parent_main_color = {
        "Mobile": "#0072B2",
        "Computing": "#D55E00",
        "Audio & Imaging": "#009E73",
        "Lifestyle": "#CC79A7"
    }
    bar_cols_4 = [parent_main_color[sub_parent_map[s]] for s in sub_tot.index]

    y_positions = range(len(sub_tot))
    bars = ax4.barh(y_positions, sub_tot.values, color=bar_cols_4, height=0.62)
    ax4.set_yticks(y_positions)
    ax4.set_yticklabels(sub_tot.index, fontsize=9.5)
    ax4.set_xlim(0, 500)
    ax4.set_xlabel("Net revenue (PKR m, sum)")
    
    for b, val, pct in zip(bars, sub_tot.values, sub_pcts.values):
        ax4.text(val + 6, b.get_y() + b.get_height() / 2, f"PKR {val:.1f}M  ({pct:.1f}%)",
                 va="center", fontsize=8.5, fontweight="bold", color=PALETTE["ink"])
        
    ax4.set_title("4 · Exact Sub-Category Ranking: Phones Dominate at 423.8M; Drones Trailing at 41.2M",
                  fontsize=10.5, fontweight="bold", pad=8)
    ax4.spines["top"].set_visible(False)
    ax4.spines["right"].set_visible(False)

    # Global Source & Methodology Note stamped at bottom
    source_note = (
        "Methodology & Audit: 12,670 raw hourly rows parsed via dayfirst dual-parser; 286 timestamp duplicates dropped; "
        "287 sentinel rows (-1) linearly interpolated (limit=3); 13 calendar outage days (312 missing hours) preserved as breaks. "
        "Catalogue: Duplicate SKU-0127 in Wearables dropped; 7 negative net revenue SKUs (-1.07M PKR) split out. Synthetic data for CDB601220."
    )
    fig.text(0.5, -0.02, source_note, ha="center", fontsize=8, color=PALETTE["ink_soft"])

    # Save figure BEFORE plt.show()
    save_fig(fig, FIG_PATH, source_note)
    plt.close(fig)
    print(f"\n[Figure Export Successful]: {FIG_PATH} (300 DPI tight bbox)")


if __name__ == "__main__":
    build_figure()
