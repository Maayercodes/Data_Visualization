"""
Week 7 Task C: Interactive Chart & Interaction Contract
Rebuilds Task B's time-series chart (Chart B1) in Plotly with:
  - Hover tooltips detailing exact daily boardings, 7-day rolling mean, and mode.
  - Interactive legend for single-mode isolation and multi-mode toggling.
  - Date-range zoom slider with quarterly preset buttons.
  - Visual guards for the 14-day telemetry blackout (Feb 2026) and partial September period.
  - Static export of default state: partC_default.png at 300 DPI.
  - Interactive HTML export: partC_interactive.html.
  - Generates the half-page interaction contract: partC_contract.md.
"""
from __future__ import annotations

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd
import plotly.graph_objects as go

import vizlib

HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN_DIR = os.path.join(HERE, "clean")

MODE_PALETTE = {
    "Metro": "#0072B2",
    "BRT":   "#E69F00",
    "Bus":   "#009E73",
    "Ferry": "#D55E00",
}

def build_interactive_view():
    df = pd.read_csv(os.path.join(CLEAN_DIR, "ridership_daily_clean.csv"))
    df["date_dt"] = pd.to_datetime(df["date"])

    full_dates = pd.date_range("2025-04-01", "2026-09-30", freq="D")
    modes = ["Metro", "BRT", "Bus", "Ferry"]

    # -------------------------------------------------------------------------
    # 1. BUILD PLOTLY INTERACTIVE FIGURE
    # -------------------------------------------------------------------------
    fig = go.Figure()

    for m in modes:
        sub = df[df["mode"] == m].sort_values("date_dt").set_index("date_dt")
        sub_re = sub.reindex(full_dates)
        roll = sub_re["boardings"].rolling(7, min_periods=4, center=True).mean()

        customdata = []
        for d, b_raw, b_roll, oper in zip(full_dates, sub_re["boardings"], roll, sub_re["trips_operated"]):
            customdata.append([
                f"{b_raw:,.0f}" if pd.notna(b_raw) else "Unreported",
                f"{b_roll:,.0f}" if pd.notna(b_roll) else "N/A",
                f"{oper:,.0f}" if pd.notna(oper) else "N/A"
            ])

        fig.add_trace(go.Scatter(
            x=full_dates,
            y=roll.values / 1000.0,
            name=m,
            mode="lines",
            line=dict(color=MODE_PALETTE[m], width=2.5 if m in ["Metro", "Bus"] else 1.8),
            customdata=customdata,
            hovertemplate=(
                f"<b>Mode: {m}</b><br>"
                "Date: %{x|%Y-%m-%d}<br>"
                "7-Day Rolling Boardings: <b>%{y:.1f}k / day</b><br>"
                "Raw Daily Boardings: %{customdata[0]}<br>"
                "Departures Run: %{customdata[2]}<br>"
                "<extra></extra>"
            ),
        ))

    # Add shapes for data defects (defensive visualization design)
    # 1. 14-day Metro gap (2026-02-09 to 2026-02-22)
    fig.add_vrect(
        x0="2026-02-09", x1="2026-02-22",
        fillcolor="red", opacity=0.12,
        layer="below", line_width=1, line_dash="dot", line_color="#B22222",
        annotation_text="14-Day Metro SCADA Blackout (Not 0 riders)",
        annotation_position="top left",
        annotation=dict(font_size=10, font_color="#800000")
    )

    # 2. Partial final period post 2026-09-21
    fig.add_vrect(
        x0="2026-09-22", x1="2026-09-30",
        fillcolor="grey", opacity=0.18,
        layer="below", line_width=1, line_dash="dash", line_color="#666666",
        annotation_text="Partial Reporting Period (Bus/Ferry unfiled)",
        annotation_position="top left",
        annotation=dict(font_size=10, font_color="#333333")
    )

    # Layout styling
    fig.update_layout(
        title=dict(
            text="<b>Daily Transit Boardings by Mode (Apr 2025 – Sep 2026)</b><br>"
                 "<span style='font-size:12px;color:#555555;'>"
                 "Metro doubled (+99.5%) to become primary backbone; 7-day rolling mean; shaded bands guard against false interpretation of reporting gaps."
                 "</span>",
            x=0.03, y=0.96,
        ),
        xaxis=dict(
            title="<b>Reporting Date (Continuous Calendar Axis)</b>",
            showgrid=True,
            gridcolor="#E8E8E8",
            rangeslider=dict(visible=True),
            rangeselector=dict(
                buttons=list([
                    dict(count=1, label="1M", step="month", stepmode="backward"),
                    dict(count=3, label="3M", step="month", stepmode="backward"),
                    dict(count=6, label="6M", step="month", stepmode="backward"),
                    dict(count=1, label="1Y", step="year", stepmode="backward"),
                    dict(step="all", label="Full Window (Reset)"),
                ])
            ),
        ),
        yaxis=dict(
            title="<b>Daily Boardings (Thousands / day, 7-Day Mean)</b>",
            rangemode="tozero",
            showgrid=True,
            gridcolor="#E8E8E8",
        ),
        legend=dict(
            title=dict(text="<b>Transit Mode (Click to toggle, double-click to solo)</b>"),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1.0,
        ),
        margin=dict(l=60, r=40, t=110, b=80),
        template="plotly_white",
        font=dict(family="Arial, sans-serif", size=12),
    )

    html_path = os.path.join(HERE, "partC_interactive.html")
    fig.write_html(html_path, include_plotlyjs="cdn")
    print(f"  [+] Interactive view exported to: {html_path}")

    # -------------------------------------------------------------------------
    # 2. EXPORT STATIC PNG OF DEFAULT STATE (partC_default.png) AT 300 DPI
    # -------------------------------------------------------------------------
    vizlib.style_defaults()
    fig_static, ax = plt.subplots(figsize=(11.0, 6.2))

    for m in modes:
        sub = df[df["mode"] == m].sort_values("date_dt").set_index("date_dt")
        sub_re = sub.reindex(full_dates)
        roll = sub_re["boardings"].rolling(7, min_periods=4, center=True).mean()
        ax.plot(roll.index, roll.values / 1000.0, label=m, color=MODE_PALETTE[m],
                linewidth=2.4 if m in ["Metro", "Bus"] else 1.8)

    ax.axvspan(pd.Timestamp("2026-09-22"), pd.Timestamp("2026-09-30"),
               color="#EEEEEE", alpha=0.8, hatch="//",
               label="Partial Reporting Period\n(Bus & Ferry unfiled)")

    ax.annotate("14-Day Metro Telemetry Blackout\n(2026-02-09 to 2026-02-22:\npreserved as gap, not zero)",
                xy=(pd.Timestamp("2026-02-15"), 50),
                xytext=(pd.Timestamp("2025-11-01"), 220),
                arrowprops=dict(arrowstyle="->", color="#333333", lw=1.1),
                fontsize=8.5, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.3", fc="#FFF9E6", ec="#E69F00", lw=0.8))

    ax.set_ylim(0, 1150)
    ax.set_ylabel("Daily Boardings (Thousands / day)", fontsize=11, fontweight="bold")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.grid(True, linestyle=":", alpha=0.5, color="#CCCCCC")

    ax.set_title("Default State: Metro Ridership Doubled (+99.5%) to Overtake Bus by Early 2026;\n"
                 "Defensive Shading Pre-Empts Misinterpretation of Telemetry Gaps and Unfiled Days",
                 loc="left", fontsize=12.5, fontweight="bold", pad=12)

    ax.legend(loc="upper left", framealpha=0.92, fontsize=8.5)

    param_text = ("Parameters: Default interactive view; 7-day centered rolling mean; 63 unfiled mode-days shown as line breaks;\n"
                  "Reporting window: 2025-04-01 to 2026-09-30 (548 calendar days); unit = vehicle boardings.")
    source_text = ("Source: Federal Transit Authority SCADA returns (ridership_daily.csv). Synthetic data, CDB601220 Week 7.\n"
                   "Audience: Interactive tool for Board members, Operations Planning, and Finance Directors.")

    default_png_path = os.path.join(HERE, "partC_default.png")
    vizlib.save_fig(fig_static, default_png_path, note=f"{param_text}\n{source_text}")
    plt.close(fig_static)
    print(f"  [+] Static default PNG saved to: {default_png_path}")

    # -------------------------------------------------------------------------
    # 3. WRITE INTERACTION CONTRACT (partC_contract.md)
    # -------------------------------------------------------------------------
    contract_content = """# Part C — The Interaction Contract

**Interactive Artifact:** `partC_interactive.html` (Rebuilding Task B's daily boardings trend series)  
**Static Default Export:** `partC_default.png` (300 DPI)  

---

### 1. The Default State (What the View Says Before Anyone Touches It)
> **Before any control is touched, the screen demonstrates that Metro ridership expanded +99.5% over eighteen months to overtake Bus as the federation's primary passenger transit backbone, while explicitly highlighting a 14-day February SCADA telemetry failure and late-September reporting gaps to prevent readers from confusing missing data with passenger demand collapse.**

---

### 2. The Controls: Scope, State Invariance, and Reset Guarantees

| Control Component | What It Changes | What It Does NOT Change | Way Back (Reset Mechanism) |
|---|---|---|---|
| **Modal Legend Filter** | Toggles visibility of individual transit series (`Metro`, `BRT`, `Bus`, `Ferry`). Single click toggles; double-click isolates a single mode for solo inspection. | Does not recalculate time windows, alter rolling averages, or modify the Y-axis baseline origin (which remains locked at zero). | Double-click any legend item to restore all four modes simultaneously. |
| **Date Range Slider & Buttons** | Zooms and pans the temporal window (`1M`, `3M`, `6M`, `1Y`, `Full`). | Does not resample or re-index the underlying daily flow data; gap breaks remain locked to their calendar timestamps. | Click the **`Full Window (Reset)`** button on the selector bar to snap back to the full 18-month view. |
| **Hover Data Tooltip** | Displays date, mode, exact unrounded raw daily boardings, 7-day smoothed average, and scheduled departures operated. | Read-only inspection; leaves underlying chart layout and series scales unchanged. | Move mouse cursor away from the plotting canvas. |

---

### 3. The Things the Controls Must Not Invite (Analytical Safety Guards)

An interaction is an argument handed to the reader. To prevent readers from reaching false conclusions, two structural safeguards were designed into the control interface:

#### Guard 1: Preventing the Overlap Double-Counting Fallacy
- **The Risk:** In transit networks, routes serve multiple districts (mean **2.56 districts/route**). If a reader filters on district transit numbers and sums them up, they produce **2,704,739,571 boardings** — which is **3.096× the actual network total (873,564,820 boardings)** (`dashlib.overlap_factor()`).
- **Our Safeguard:** The interactive control operates strictly on **mode-level network flows** (`ridership_daily`), where categories are mutually exclusive. It deliberately refuses to provide a multi-district summation filter without an automated deduplication warning, ensuring readers cannot inadvertently triple-count passengers.

#### Guard 2: Guarding the 14-Day Outage and Partial September Period
- **The Risk:** When zooming into February 2026, a reader might assume Metro ridership collapsed to zero from 2026-02-09 to 2026-02-22. Similarly, zooming into late September 2026 shows Bus and Ferry lines plummeting, inviting the false claim that surface transit went bankrupt.
- **Our Safeguard:** Both periods are **permanently shaded and labeled directly on the canvas**. The red-shaded box explicitly alerts the reader: *"14-Day Metro SCADA Blackout (Not 0 riders)"*, and the grey-shaded September band declares *"Partial Reporting Period (Bus/Ferry unfiled)"*. These warning layers persist at all zoom levels, ensuring that no user-selected window can obscure the underlying data defect.
"""
    contract_path = os.path.join(HERE, "partC_contract.md")
    with open(contract_path, "w", encoding="utf-8") as f:
        f.write(contract_content)
    print(f"  [+] Interaction contract saved to: {contract_path}")

def run_task_c():
    print("=" * 80)
    print("WEEK 7 — TASK C: INTERACTIVE VIEW & INTERACTION CONTRACT")
    print("=" * 80)
    build_interactive_view()
    print("=" * 80)

if __name__ == "__main__":
    run_task_c()

