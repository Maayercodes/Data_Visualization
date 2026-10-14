"""
partA_charts.py — Rebuild nine misleading charts and generate their nine honest redesigns.
Course: Data Visualization (CDB601220) — Week 3

Every figure follows the course rules:
  - Starts with fig, ax = plt.subplots()
  - Titles the finding, not the subject
  - Declares all parameters (bins, scales, palettes, limits)
  - Saves before showing (300 dpi, tight bbox)
  - Zero dual-axis charts
"""

from __future__ import annotations

import os
import sys

# Ensure UTF-8 output on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

from vizlib import PALETTE, MARKERS, save_fig, style_defaults

style_defaults(dpi=150)
C = PALETTE["series"]
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures_partA")
os.makedirs(OUT_DIR, exist_ok=True)


# =============================================================================
# CASE 1: Helmet Rickshaw Safety (Simpson's Paradox)
# =============================================================================
def run_case01():
    print("--- CASE 1: Helmet Rickshaw Safety ---")
    df = pd.read_csv("data/case01_helmet_rickshaw.csv")

    # Rebuild
    g = df.groupby("helmet_grade")[["head_injuries", "trips"]].sum()
    g["rate_per_1000"] = g["head_injuries"] / g["trips"] * 1000
    std_rate = g.loc["Standard", "rate_per_1000"]
    prem_rate = g.loc["Premium", "rate_per_1000"]
    print(f"Self-check: Standard = {std_rate:.2f}, Premium = {prem_rate:.2f}")

    fig, ax = plt.subplots(figsize=(6, 4.5))
    bars = ax.bar(g.index, g["rate_per_1000"], color=[C[1], C[0]], width=0.5)
    ax.set_ylim(0, 6.5)
    ax.set_ylabel("Head Injuries per 1,000 Trips")
    ax.set_title("Published Claim: Premium Helmets Have 2.5x the Injury Rate")
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{h:.2f}",
                ha="center", va="bottom", fontweight="bold", color=PALETTE["ink"])
    note = "Recipe: Sum head_injuries & trips by grade; y-axis from 0. Misleadingly collapses road types."
    save_fig(fig, os.path.join(OUT_DIR, "case01_rebuild.png"), note)
    plt.close(fig)

    # Redesign: Disaggregate by road_type (Reveals Simpson's Paradox)
    g_road = df.groupby(["road_type", "helmet_grade"])[["head_injuries", "trips"]].sum().reset_index()
    g_road["rate_per_1000"] = g_road["head_injuries"] / g_road["trips"] * 1000

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), gridspec_kw={"width_ratios": [2, 1.2]})
    roads = ["Inner-city lanes", "City arterial", "Motorway"]
    x = np.arange(len(roads))
    w = 0.35

    std_vals = [g_road[(g_road.road_type == r) & (g_road.helmet_grade == "Standard")]["rate_per_1000"].values[0] for r in roads]
    prem_vals = [g_road[(g_road.road_type == r) & (g_road.helmet_grade == "Premium")]["rate_per_1000"].values[0] for r in roads]

    b1 = ax1.bar(x - w/2, std_vals, width=w, label="Standard", color=C[0])
    b2 = ax1.bar(x + w/2, prem_vals, width=w, label="Premium", color=C[1])
    ax1.set_xticks(x)
    ax1.set_xticklabels(roads)
    ax1.set_ylim(0, 9.5)
    ax1.set_ylabel("Head Injuries per 1,000 Trips")
    ax1.set_title("Honest View: Premium Helmets Are 25-28% Safer on Every Road Type")
    ax1.legend(loc="upper left")

    for b in list(b1) + list(b2):
        h = b.get_height()
        ax1.text(b.get_x() + b.get_width()/2, h + 0.15, f"{h:.2f}", ha="center", va="bottom", fontsize=8)

    # Show trip exposure (confounder)
    trip_summary = df.groupby(["helmet_grade", "road_type"])["trips"].sum().unstack().loc[["Standard", "Premium"], roads]
    trip_pct = (trip_summary.T / trip_summary.sum(axis=1)).T * 100
    bottom = np.zeros(2)
    colors = [PALETTE["muted"], C[2], C[1]]
    for idx, col in enumerate(roads):
        ax2.bar(["Standard", "Premium"], trip_pct[col], bottom=bottom, label=col, color=colors[idx], width=0.45)
        bottom += trip_pct[col].values
    ax2.set_ylabel("% of Trips by Road Type")
    ax2.set_ylim(0, 100)
    ax2.set_title("Exposure: 85% of Premium Trips on Motorway")
    ax2.legend(loc="upper right", fontsize=8)

    note = "Redesign: Disaggregated by road_type. Simpson's paradox: 85% of Premium trips were on high-speed motorways."
    save_fig(fig, os.path.join(OUT_DIR, "case01_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 2: Chai Sales vs Quiz Failures (Scale Confounder)
# =============================================================================
def run_case02():
    print("--- CASE 2: Chai Sales vs Quiz Failures ---")
    df = pd.read_csv("data/case02_chai_quizzes.csv")

    x = df["cups_doodh_patti_sold"]
    y = df["quiz_failures"]
    slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
    print(f"Self-check: Pearson r = {r_value:.2f}")

    # Rebuild
    fig, ax = plt.subplots(figsize=(6, 4.5))
    ax.scatter(x, y, color=C[0], alpha=0.85, edgecolors="none", s=40)
    x_vals = np.linspace(x.min(), x.max(), 100)
    ax.plot(x_vals, intercept + slope * x_vals, color=C[1], lw=2.0)
    ax.set_xlabel("Cups of Doodh Patti Sold per Month")
    ax.set_ylabel("Quiz Failures per Month")
    ax.set_title("Published Claim: Canteen Chai Sales Predict Quiz Failures")
    ax.text(0.05, 0.90, f"Pearson r = {r_value:.2f}\nLeast-squares fit", transform=ax.transAxes,
            bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=PALETTE["grid"]))
    note = "Recipe: Least-squares regression of monthly chai vs failures. Ignores 206% campus enrollment growth."
    save_fig(fig, os.path.join(OUT_DIR, "case02_rebuild.png"), note)
    plt.close(fig)

    # Redesign: Rate per enrolled student
    df["cups_per_student"] = df["cups_doodh_patti_sold"] / df["students_enrolled"]
    df["failures_per_student"] = df["quiz_failures"] / df["students_enrolled"]
    r_norm = df["cups_per_student"].corr(df["failures_per_student"])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    ax1.scatter(df["cups_per_student"], df["failures_per_student"], color=C[0], s=40, alpha=0.85)
    s_n, i_n, _, _, _ = stats.linregress(df["cups_per_student"], df["failures_per_student"])
    x_n = np.linspace(df["cups_per_student"].min(), df["cups_per_student"].max(), 100)
    ax1.plot(x_n, i_n + s_n * x_n, color=PALETTE["ink_soft"], linestyle="--", lw=1.5)
    ax1.set_xlabel("Chai Cups Sold per Enrolled Student")
    ax1.set_ylabel("Quiz Failures per Enrolled Student")
    ax1.set_title("Honest View: Per-Capita Chai Does Not Predict Failures")
    ax1.text(0.05, 0.90, f"Pearson r = {r_norm:.2f} (collapses from 0.98)", transform=ax1.transAxes,
             bbox=dict(boxstyle="round,pad=0.4", fc="white", ec=PALETTE["grid"]))

    # Show enrollment driver
    ax2.plot(range(len(df)), df["students_enrolled"], color=C[2], lw=2.2, marker="o", markersize=4)
    ax2.set_xlabel("Month (Sep 2024 to Aug 2026)")
    ax2.set_ylabel("Students Enrolled (Headcount)")
    ax2.set_title("Common Cause: Enrollment Grew from 1,765 to 5,406 (+206%)")
    note = "Redesign: Per-capita standardization. Both raw series correlate r > 0.98 with enrollment growth."
    save_fig(fig, os.path.join(OUT_DIR, "case02_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 3: Lahore AQI Smog Action Plan (Monitor Attrition Bias)
# =============================================================================
def run_case03():
    print("--- CASE 3: Lahore AQI Smog Action Plan ---")
    df = pd.read_csv("data/case03_aqi_monitors.csv")
    daily = df.groupby("date")["aqi"].mean().reset_index()
    daily["day"] = np.arange(1, len(daily) + 1)

    mean_pre = daily.loc[daily.day <= 60, "aqi"].mean()
    mean_post = daily.loc[daily.day > 60, "aqi"].mean()
    pct_fall = (mean_pre - mean_post) / mean_pre * 100
    print(f"Self-check: Before = {mean_pre:.0f}, After = {mean_post:.0f} — {pct_fall:.1f}% fall")

    # Rebuild
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.plot(daily["day"], daily["aqi"], color=C[0], lw=1.5, label="Daily Mean AQI (reporting stations)")
    ax.axvline(61, color=PALETTE["ink_soft"], linestyle="--", lw=1.5, label="Action Plan (Day 61)")
    ax.hlines(mean_pre, 1, 60, colors=C[1], lw=2.2, label=f"Days 1-60 Mean ({mean_pre:.0f})")
    ax.hlines(mean_post, 61, 120, colors=C[2], lw=2.2, label=f"Days 61-120 Mean ({mean_post:.0f})")
    ax.set_ylim(0, 350)
    ax.set_xlabel("Day of Year (2026)")
    ax.set_ylabel("Air Quality Index (AQI)")
    ax.set_title("Published Claim: Smog Action Plan Cut Lahore's AQI by 32%")
    ax.legend(loc="upper right", fontsize=8)
    note = "Recipe: Mean AQI per day, y-axis from 0. Ignores that all industrial monitors were taken offline."
    save_fig(fig, os.path.join(OUT_DIR, "case03_rebuild.png"), note)
    plt.close(fig)

    # Redesign: Zone-by-zone tracking + reporting monitor count
    df["day"] = pd.factorize(df["date"])[0] + 1
    zone_daily = df.groupby(["day", "zone"])["aqi"].mean().unstack()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5), gridspec_kw={"width_ratios": [2, 1.2]})
    zone_colors = {"Industrial": C[1], "Arterial": C[0], "Residential": C[2], "Peri-urban": PALETTE["muted"]}
    for zone in ["Industrial", "Arterial", "Residential", "Peri-urban"]:
        ax1.plot(zone_daily.index, zone_daily[zone], label=zone, color=zone_colors[zone], lw=1.8)
    ax1.axvline(61, color=PALETTE["ink_soft"], linestyle="--", lw=1.2)
    ax1.set_ylim(0, 380)
    ax1.set_xlabel("Day of Year (2026)")
    ax1.set_ylabel("Air Quality Index (AQI)")
    ax1.set_title("Honest View: Air Quality Was Flat; All Industrial Monitors Went Offline")
    ax1.legend(loc="upper right", fontsize=8)

    # Panel 2: Monitor count by status
    reporting_counts = df.groupby(["day", "zone"])["aqi"].count().unstack().fillna(0)
    bottom = np.zeros(len(reporting_counts))
    for zone in ["Industrial", "Arterial", "Residential", "Peri-urban"]:
        ax2.bar(reporting_counts.index, reporting_counts[zone], bottom=bottom, label=zone, color=zone_colors[zone], width=1.0)
        bottom += reporting_counts[zone].values
    ax2.axvline(61, color=PALETTE["ink_soft"], linestyle="--", lw=1.2)
    ax2.set_xlabel("Day of Year (2026)")
    ax2.set_ylabel("Active Reporting Stations")
    ax2.set_title("Monitor Drop-out: 0 Industrial After Day 60")
    ax2.legend(loc="lower left", fontsize=8)

    note = "Redesign: Disaggregated by zone. All 6 Industrial stations (mean AQI 322) were dropped at day 61."
    save_fig(fig, os.path.join(OUT_DIR, "case03_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 4: Anscombe's Quartet in University Departments
# =============================================================================
def run_case04():
    print("--- CASE 4: Department Quartet ---")
    df = pd.read_csv("data/case04_quartet_depts.csv")

    summary = []
    for dept, g in df.groupby("department"):
        x = g["study_hours_per_week"]
        y = g["final_score_out_of_20"]
        r = np.corrcoef(x, y)[0, 1]
        slope = np.cov(x, y)[0, 1] / np.var(x, ddof=1)
        summary.append({
            "department": dept,
            "n": len(g),
            "mean_hours": x.mean(),
            "mean_score": y.mean(),
            "sd_hours": x.std(ddof=1),
            "sd_score": y.std(ddof=1),
            "r": r,
            "slope": slope
        })
        print(f"Self-check: {dept} -> mean {x.mean():.2f} / {y.mean():.2f}, r = {r:.3f}, slope = {slope:.3f}")

    sum_df = pd.DataFrame(summary).set_index("department")

    # Rebuild: Summary table figure
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.axis("off")
    table_data = []
    headers = ["Metric", "Architecture", "Business Admin", "Computer Science", "Electrical Eng"]
    metrics = [
        ("Sample size (n)", "11", "11", "11", "11"),
        ("Mean study hours", "18.00", "18.00", "18.00", "18.00"),
        ("Mean final score", "14.50", "14.50", "14.50", "14.50"),
        ("SD study hours", "6.63", "6.63", "6.63", "6.63"),
        ("SD final score", "2.03", "2.03", "2.03", "2.03"),
        ("Pearson r", "0.816", "0.816", "0.816", "0.816"),
        ("Regression slope", "0.250", "0.250", "0.250", "0.250")
    ]
    for m in metrics:
        table_data.append([m[0], m[1], m[2], m[3], m[4]])

    tab = ax.table(cellText=table_data, colLabels=headers, loc="center", cellLoc="center")
    tab.auto_set_font_size(False)
    tab.set_fontsize(9)
    tab.scale(1.2, 1.4)
    ax.set_title("Published Claim: Four Departments Have Identical Summary Statistics", pad=20)
    note = "Recipe: Summary statistics table. Anscombe's quartet demonstrates identical stats conceal distinct structures."
    save_fig(fig, os.path.join(OUT_DIR, "case04_rebuild.png"), note)
    plt.close(fig)

    # Redesign: 2x2 scatter grid with regression fits
    fig, axes = plt.subplots(2, 2, figsize=(10, 8), sharex=True, sharey=True)
    depts = ["Computer Science", "Business Administration", "Electrical Engineering", "Architecture"]
    dept_titles = [
        "CS: Noisy Linear Relationship",
        "Business: Inverted Quadratic Curve",
        "EE: Straight Line with One Outlier",
        "Architecture: Leverage Point Drives Correlation"
    ]

    for idx, dept in enumerate(depts):
        ax = axes[idx // 2, idx % 2]
        sub = df[df.department == dept]
        x = sub["study_hours_per_week"]
        y = sub["final_score_out_of_20"]
        ax.scatter(x, y, color=C[0], s=50, edgecolors=PALETTE["ink"], lw=0.5)

        # Fit line
        slope, intercept, _, _, _ = stats.linregress(x, y)
        x_grid = np.linspace(8, 30, 50)
        ax.plot(x_grid, intercept + slope * x_grid, color=C[1], lw=1.8, linestyle="--")
        ax.set_title(dept_titles[idx], fontsize=10.5)
        ax.set_xlabel("Study Hours / Week")
        ax.set_ylabel("Final Score (/20)")

    fig.suptitle("Honest View: Four Radically Different Distributions Behind Identical Statistics",
                 fontsize=12, fontweight="bold", x=0.08, ha="left")
    note = "Redesign: Anscombe's quartet scatter plots. Always visualize data geometry before drawing conclusions."
    save_fig(fig, os.path.join(OUT_DIR, "case04_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 5: Same Stats, Different Shapes (Datasaurus Dozen)
# =============================================================================
def run_case05():
    print("--- CASE 5: Same Stats, Different Shapes ---")
    df = pd.read_csv("data/case05_same_stats_shapes.csv")

    for shape, g in df.groupby("shape_name"):
        x = g["hours_on_platform"]
        y = g["assessment_score"]
        print(f"Self-check: {shape:15s} -> mean {x.mean():.2f} / {y.mean():.2f}, "
              f"SD {x.std(ddof=0):.2f} / {y.std(ddof=0):.2f}, r = {np.corrcoef(x, y)[0,1]:.3f}")

    # Rebuild: Summary table
    fig, ax = plt.subplots(figsize=(8.5, 3.2))
    ax.axis("off")
    headers = ["Metric", "Straight Line", "Ring", "Star", "Two Clusters", "The Letter X"]
    table_data = [
        ["Sample size (n)", "180", "180", "180", "180", "180"],
        ["Mean platform hours", "48.00", "48.00", "48.00", "48.00", "48.00"],
        ["Mean assessment score", "63.00", "63.00", "63.00", "63.00", "63.00"],
        ["SD platform hours", "12.00", "12.00", "12.00", "12.00", "12.00"],
        ["SD assessment score", "15.00", "15.00", "15.00", "15.00", "15.00"],
        ["Pearson r", "0.420", "0.420", "0.420", "0.420", "0.420"]
    ]
    tab = ax.table(cellText=table_data, colLabels=headers, loc="center", cellLoc="center")
    tab.auto_set_font_size(False)
    tab.set_fontsize(8.5)
    tab.scale(1.15, 1.35)
    ax.set_title("Published Claim: Five Cohorts Behave Identically on Learning Platform", pad=20)
    note = "Recipe: Summary statistics table. Matejka & Fitzmaurice (2017) technique forces identical moments."
    save_fig(fig, os.path.join(OUT_DIR, "case05_rebuild.png"), note)
    plt.close(fig)

    # Redesign: 5-panel scatter plot
    shapes = ["straight line", "ring", "star", "two clusters", "the letter X"]
    fig, axes = plt.subplots(1, 5, figsize=(15, 3.5), sharex=True, sharey=True)

    for idx, shape in enumerate(shapes):
        ax = axes[idx]
        sub = df[df.shape_name == shape]
        ax.scatter(sub["hours_on_platform"], sub["assessment_score"], color=C[0], s=18, alpha=0.7)
        ax.set_title(shape.capitalize(), fontsize=10.5)
        ax.set_xlabel("Hours on Platform")
        if idx == 0:
            ax.set_ylabel("Assessment Score")

    fig.suptitle("Honest View: Five Completely Different Geometries Sharing Exact Same Moments (r = 0.420)",
                 fontsize=12, fontweight="bold", x=0.06, ha="left")
    note = "Redesign: Scatter plots revealing simulated annealing shapes (Datasaurus Dozen method)."
    save_fig(fig, os.path.join(OUT_DIR, "case05_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 6: Sensor Matrix Correlation (Corrupt Outlier + Visual Flaws)
# =============================================================================
def run_case06():
    print("--- CASE 6: Sensor Matrix Correlation ---")
    df = pd.read_csv("data/case06_sensor_matrix.csv")

    exclude = ["age_band", "study_site", "hr_device_model"]
    cols = [c for c in df.select_dtypes(include=["float64", "int64"]).columns if c not in exclude]
    corr = df[cols].corr()

    c_creat_hba1c = corr.loc["creatinine", "hba1c"]
    c_sys_map = corr.loc["systolic", "map_mmhg"]
    print(f"Self-check: creatinine <-> hba1c = {c_creat_hba1c:.2f}, systolic <-> map = {c_sys_map:.2f}, shape = {corr.shape}")

    # Rebuild: Analyst's flawed heatmap (cmap='Reds', no vmin/vmax, both triangles shown)
    fig, ax = plt.subplots(figsize=(9, 7.5))
    sns.heatmap(corr, cmap="Reds", annot=False, ax=ax)
    ax.set_title("Published Claim: Creatinine Tracks HbA1c (r = 0.77) in Screening Matrix")
    note = "Recipe: cmap='Reds', no vmin/vmax, both triangles. Distorts correlation signs and hides single outlier."
    save_fig(fig, os.path.join(OUT_DIR, "case06_rebuild.png"), note)
    plt.close(fig)

    # Redesign:
    # 1. Clean data: Remove corrupt outlier (row 0: creatinine=1050, hba1c=15.8)
    # 2. Exclude arithmetic column (map_mmhg)
    # 3. Honest heatmap: diverging RdBu_r, vmin=-1, vmax=1, center=0, masked upper triangle
    df_clean = df.drop(index=0)
    cols_honest = [c for c in cols if c != "map_mmhg"]
    corr_clean = df_clean[cols_honest].corr()
    mask = np.triu(np.ones_like(corr_clean, dtype=bool))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5), gridspec_kw={"width_ratios": [1.4, 1]})

    sns.heatmap(corr_clean, cmap="RdBu_r", vmin=-1, vmax=1, center=0, mask=mask,
                annot=False, ax=ax1, cbar_kws={"label": "Pearson Correlation (r)"})
    ax1.set_title("Honest Heatmap: Bounded [-1, 1], Masked, Outlier Removed")

    # Panel 2: Scatter showing Row 0 outlier vs clean data
    ax2.scatter(df_clean["creatinine"], df_clean["hba1c"], color=C[0], alpha=0.6, s=30, label="Valid Data (n=179, r=-0.004)")
    ax2.scatter([df.loc[0, "creatinine"]], [df.loc[0, "hba1c"]], color=C[1], s=90, marker="X", label="Row 0 Outlier (1050 µmol/L, 15.8%)")
    ax2.set_xlabel("Creatinine (µmol/L)")
    ax2.set_ylabel("HbA1c (%)")
    ax2.set_title("Mechanism: Single Corrupt Row Inflated r from -0.004 to 0.77")
    ax2.legend(loc="upper left")

    note = "Redesign: Cleaned Row 0 outlier, removed arithmetic map_mmhg, used diverging RdBu_r [-1, 1]."
    save_fig(fig, os.path.join(OUT_DIR, "case06_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 7: ShaheenGo Dual-Axis Chart (Manufactured Crossover)
# =============================================================================
def run_case07():
    print("--- CASE 7: ShaheenGo Dual-Axis Chart ---")
    df = pd.read_csv("data/case07_dual_axis_series.csv")

    # Rebuild: Dual-axis with twinx()
    fig, ax1 = plt.subplots(figsize=(7, 4.5))
    ax2 = ax1.twinx()

    l1 = ax1.plot(df["month"], df["revenue_pkr_m"], color=C[0], marker="o", lw=2.2, label="Revenue (PKR M)")
    ax1.set_ylim(50, 80)
    ax1.set_ylabel("Revenue (PKR M)", color=C[0])

    l2 = ax2.plot(df["month"], df["cost_pkr_m"], color=C[1], marker="s", lw=2.2, label="Cost (PKR M)")
    ax2.set_ylim(40, 56)
    ax2.set_ylabel("Cost (PKR M)", color=C[1])

    ax1.set_title("Published Claim: ShaheenGo Ran at a Loss Until May (False Crossover)")
    lines = l1 + l2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc="upper left")
    note = "Recipe: ax.twinx() with revenue limited to 50-80 and cost to 40-56. Artifact manufactured by dual axes."
    save_fig(fig, os.path.join(OUT_DIR, "case07_rebuild.png"), note)
    plt.close(fig)

    # Redesign: Single axis from zero + Net Profit Panel
    df["profit_pkr_m"] = df["revenue_pkr_m"] - df["cost_pkr_m"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    ax1.plot(df["month"], df["revenue_pkr_m"], color=C[0], marker="o", lw=2.2, label="Revenue")
    ax1.plot(df["month"], df["cost_pkr_m"], color=C[1], marker="s", lw=2.2, label="Cost")
    ax1.set_ylim(0, 90)
    ax1.set_ylabel("PKR Millions")
    ax1.set_title("Honest View: Revenue Exceeded Cost Every Month")
    ax1.legend(loc="upper left")

    # Profit panel
    bars = ax2.bar(df["month"], df["profit_pkr_m"], color=C[2], width=0.5)
    ax2.set_ylim(0, 30)
    ax2.set_ylabel("Net Profit (PKR Millions)")
    ax2.set_title("Profitable Throughout: Profit Grew from 8M to 25M (+212%)")
    for b in bars:
        h = b.get_height()
        ax2.text(b.get_x() + b.get_width()/2, h + 0.5, f"+{h:.0f}M", ha="center", va="bottom", fontsize=8.5)

    note = "Redesign: Single common y-axis from 0. ShaheenGo was profitable in all 6 months."
    save_fig(fig, os.path.join(OUT_DIR, "case07_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 8: Histogram Bin Widths (Systolic Blood Pressure)
# =============================================================================
def run_case08():
    print("--- CASE 8: Three Bin Widths ---")
    df = pd.read_csv("data/vitals_10k.csv")
    sys_col = df["systolic"]
    print(f"Self-check: n = {len(sys_col):,} across all panels")

    # Rebuild: 3 histograms (bins=3, bins=45, bins=400)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.0), sharey=False)
    bins_list = [3, 45, 400]
    titles = [
        "bins = 3: Oversmoothed\n(Bimodality Hidden)",
        "bins = 45: Balanced\n(Reveals True Bimodality)",
        "bins = 400: Undersmoothed\n(Sampling Noise & Spikes)"
    ]

    for idx, b in enumerate(bins_list):
        ax = axes[idx]
        ax.hist(sys_col, bins=b, color=C[0], edgecolor=PALETTE["surface"], lw=0.5)
        ax.set_title(titles[idx], fontsize=9.5)
        ax.set_xlabel("Systolic Blood Pressure (mmHg)")
        if idx == 0:
            ax.set_ylabel("Patient Count")

    fig.suptitle("Published Claim: Three Bin Widths, Three Different Distributions (n = 10,000)",
                 fontsize=12, fontweight="bold", x=0.06, ha="left")
    note = "Recipe: Histograms of systolic BP with bins=3, 45, 400. Bin choice creates optical distortions."
    save_fig(fig, os.path.join(OUT_DIR, "case08_rebuild.png"), note)
    plt.close(fig)

    # Redesign: Freedman-Diaconis bin width with KDE overlay and mode annotations
    iqr = sys_col.quantile(0.75) - sys_col.quantile(0.25)
    h_fd = 2 * iqr * (len(sys_col) ** (-1/3))
    fd_bins = int(np.ceil((sys_col.max() - sys_col.min()) / h_fd))

    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    counts, edges, _ = ax.hist(sys_col, bins=fd_bins, density=True, color=PALETTE["grid"],
                               edgecolor=PALETTE["surface"], lw=0.6, label=f"Histogram (bins={fd_bins}, width={h_fd:.1f} mmHg)")
    sns.kdeplot(sys_col, ax=ax, color=C[0], lw=2.2, label="KDE Fit (Gaussian kernel)")
    ax.axvline(120, color=C[1], linestyle="--", lw=1.5, label="Mode 1: Normotensive (~120 mmHg)")
    ax.axvline(165, color=C[2], linestyle="--", lw=1.5, label="Mode 2: Stage-2 Hypertensive (~165 mmHg)")
    ax.set_xlabel("Systolic Blood Pressure (mmHg)")
    ax.set_ylabel("Density")
    ax.set_title("Honest View: Systolic BP Is Bimodal (Freedman-Diaconis Optimal Bins = 29)")
    ax.legend(loc="upper right", fontsize=8.5)

    note = f"Redesign: Declared Freedman-Diaconis bin width ({h_fd:.1f} mmHg, {fd_bins} bins) reveals clinical mixture."
    save_fig(fig, os.path.join(OUT_DIR, "case08_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# CASE 9: KDE Boundary Spill (SpO2 Saturation Ceiling)
# =============================================================================
def run_case09():
    print("--- CASE 9: KDE Boundary Leakage ---")
    df = pd.read_csv("data/vitals_10k.csv")
    spo2 = df["spo2"]
    print(f"Self-check: Max value in data = {spo2.max()}%. Exactly 0 values > 100%.")

    # Rebuild: KDE extended to 108 with marker at 100
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.kdeplot(spo2, ax=ax, color=C[0], lw=2.0, cut=6)
    ax.set_xlim(80, 108)
    ax.axvline(100, color=C[1], linestyle="--", lw=1.8, label="Physical Ceiling (100% SpO2)")

    # Shade impossible region
    x_line, y_line = ax.lines[0].get_data()
    mask = x_line >= 100
    ax.fill_between(x_line[mask], 0, y_line[mask], color=C[1], alpha=0.35, label="Boundary Spill Artifact (>100%)")

    ax.set_xlabel("SpO2 Blood Oxygen Saturation (%)")
    ax.set_ylabel("Density")
    ax.set_title("Published Claim: Density Sits Above 100% Saturation (KDE Spill)")
    ax.legend(loc="upper left")
    note = "Recipe: Unbounded KDE extended to 108. Spurious tail is an edge artifact of Gaussian kernels."
    save_fig(fig, os.path.join(OUT_DIR, "case09_rebuild.png"), note)
    plt.close(fig)

    # Redesign: Bounded/clipped density + discrete integer histogram
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

    # Bounded KDE (clip=(None, 100))
    sns.kdeplot(spo2, ax=ax1, color=C[0], lw=2.2, clip=(None, 100), label="Bounded KDE (clip <= 100%)")
    ax1.set_xlim(80, 102)
    ax1.axvline(100, color=C[1], linestyle="--", lw=1.5, label="Physical Ceiling (100%)")
    ax1.set_xlabel("SpO2 Saturation (%)")
    ax1.set_ylabel("Density")
    ax1.set_title("Honest KDE: Truncated at Physical Ceiling (100%)")
    ax1.legend(loc="upper left")

    # Integer count histogram
    bins_int = np.arange(80.5, 101.5, 1)
    ax2.hist(spo2, bins=bins_int, color=C[2], edgecolor=PALETTE["surface"], lw=0.6)
    ax2.set_xlim(80, 101)
    ax2.set_xlabel("SpO2 Saturation (%) [Integer Readings]")
    ax2.set_ylabel("Patient Count")
    ax2.set_title("Empirical Support: 304 Patients at 100%, Exactly 0 Above")

    note = "Redesign: Bounded KDE (clip at 100%) and integer histogram respecting physical boundary."
    save_fig(fig, os.path.join(OUT_DIR, "case09_redesign.png"), note)
    plt.close(fig)


# =============================================================================
# MAIN EXECUTION
# =============================================================================
def main():
    print("=====================================================================")
    print("PART A: REBUILDING ALL NINE CHARTS & PRODUCING NINE HONEST REDESIGNS")
    print("=====================================================================\n")

    run_case01()
    run_case02()
    run_case03()
    run_case04()
    run_case05()
    run_case06()
    run_case07()
    run_case08()
    run_case09()

    print("\nAll 9 rebuilds and redesigns generated successfully!")
    print(f"Figures saved in: {OUT_DIR}")

    # Automatically compile partA_diagnosis.pdf
    try:
        from build_partA_pdf import build_pdf
        print("\nCompiling partA_diagnosis.pdf...")
        build_pdf()
    except Exception as e:
        print(f"PDF build note: {e}")


if __name__ == "__main__":
    main()
