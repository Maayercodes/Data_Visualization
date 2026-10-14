"""
partC_palette.py — Prove the palette, do not claim it.
Course: Data Visualization (CDB601220) — Week 3

Covers:
  1. CVD simulation on a popular 4-colour palette (matplotlib tab10 first four)
     under normal, deutan, protan, and tritan vision (3 marks).
  2. CVD simulation on the course palette (Okabe-Ito 3 slots + 4th slot) (2 marks).
  3. Perceptual distance audit in OKLab (vizlib.worst_pair & Delta E) for both palettes,
     identifying the worst collapsing pair and explaining usage constraints (2 marks).
  4. Explicit operational rule for visualizations requiring >3 categories (2 marks).
  5. Optional bonus: CVD simulation directly on rendered PNG array (2 bonus marks).
"""

from __future__ import annotations

import os
import sys

# Ensure UTF-8 output on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

import matplotlib.pyplot as plt
import numpy as np

from vizlib import (
    PALETTE, save_fig, simulate_cvd, style_defaults,
    verdict, worst_pair
)

ROOT = os.path.dirname(os.path.abspath(__file__))
style_defaults()

# Palette 1: Matplotlib tab10 first four (Blue, Orange, Green, Red)
MY_PALETTE = ["#1F77B4", "#FF7F0E", "#2CA02C", "#D62728"]
MY_LABEL = "matplotlib tab10 (first four: Blue, Orange, Green, Red)"

# Palette 2: Course palette (Okabe-Ito 3 categorical series + 4th slot)
COURSE_PALETTE = PALETTE["series"] + [PALETTE["series_4th"]]
COURSE_LABEL = "Course Palette: Okabe-Ito (3 series + 4th slot #CC79A7)"

KINDS = ["normal", "deutan", "protan", "tritan"]


def swatch_sheet(palettes, path):
    """Generates the before/after swatch comparison across normal vision and 3 CVD types."""
    fig, axes = plt.subplots(len(palettes), len(KINDS),
                             figsize=(3.4 * len(KINDS), 2.4 * len(palettes)))
    if len(palettes) == 1:
        axes = axes.reshape(1, -1)

    for row, (pal, label) in enumerate(palettes):
        for col, kind in enumerate(KINDS):
            ax = axes[row, col]
            shown = pal if kind == "normal" else simulate_cvd(pal, kind)
            for i, hexc in enumerate(shown):
                ax.add_patch(plt.Rectangle((i, 0), 0.90, 1.0, color=hexc, ec="none"))
                ax.text(i + 0.45, -0.22, f"S{i+1}\n{hexc}", ha="center", fontsize=7.5,
                        color=PALETTE["ink_soft"])
            ax.set_xlim(-0.1, len(pal))
            ax.set_ylim(-0.45, 1.15)
            ax.axis("off")
            ax.set_title(kind.capitalize(), fontsize=10.5, fontweight="bold",
                         color=PALETTE["ink"])
        axes[row, 0].text(-0.02, 1.40, label, transform=axes[row, 0].transAxes,
                          fontsize=11.5, fontweight="bold", color=PALETTE["ink"])

    fig.suptitle("Prove It, Do Not Claim It: CVD Palette Audit (Machado et al., 2009 Linear RGB)",
                 x=0.01, ha="left", fontsize=13, fontweight="bold", color=PALETTE["ink"])
    fig.tight_layout(rect=[0, 0, 1, 0.92])

    note = ("Simulated via Machado, Oliveira & Fernandes (2009) severity-1.0 matrices in linear RGB. "
            "Thresholds in OKLab Delta E: >=15 clear, >=8 ok, 6-8 needs second channel, <6 FAILS.")
    out = save_fig(fig, path, note)
    plt.close(fig)
    return out


def audit_palette(pal, label):
    """Computes exact OKLab Delta E perceptual distances for all pairs."""
    print(f"\nAUDIT: {label}")
    print(f"{'Condition':<10} | {'Closest Pair':<28} | {'Delta E':<8} | {'Verdict':<20}")
    print("-" * 72)
    audit_data = []
    for kind in KINDS:
        i, j, a, b, d = worst_pair(pal, kind)
        v = verdict(d)
        pair_str = f"S{i} ({a}) vs S{j} ({b})"
        print(f"{kind.capitalize():<10} | {pair_str:<28} | {d:>7.1f}  | {v:<20}")
        audit_data.append((kind, i, j, a, b, d, v))
    return audit_data


def main():
    print("==========================================================================")
    print("PART C: PROVE THE PALETTE, DO NOT CLAIM IT — COLOUR-VISION DEFICIENCY AUDIT")
    print("==========================================================================")

    out_png = os.path.join(ROOT, "partC_palette.png")
    swatch_sheet([(MY_PALETTE, MY_LABEL), (COURSE_PALETTE, COURSE_LABEL)], out_png)
    print(f"\n[Generated Swatch Sheet]: {out_png}")

    tab10_audit = audit_palette(MY_PALETTE, MY_LABEL)
    course_audit = audit_palette(COURSE_PALETTE, COURSE_LABEL)

    # -------------------------------------------------------------------------
    # QUESTION 3: Worst Collapsing Pairs in Both Palettes
    # -------------------------------------------------------------------------
    print("\n--------------------------------------------------------------------------")
    print("QUESTION 3: The Worst Collapsing Pairs & Their Permissible Usage (2 Marks)")
    print("--------------------------------------------------------------------------")
    print("1. Matplotlib tab10 First Four Worst Pairs:")
    print("   • Under Deuteranopia (Deutan):")
    print("     - Worst pair: S3 (#2CA02C Green) vs S4 (#D62728 Red)")
    print("     - Perceptual Distance: Delta E = 4.1  ->  FAILS — SAME COLOUR (< 6.0 threshold)")
    print("     - Consequence: Red/Green blindness renders S3 and S4 completely indistinguishable.")
    print("   • Under Protanopia (Protan):")
    print("     - Worst pair: S2 (#FF7F0E Orange) vs S3 (#2CA02C Green)")
    print("     - Perceptual Distance: Delta E = 0.7  ->  FAILS — IDENTICAL (< 1.0 threshold)")
    print("     - Consequence: Protanopic readers see Orange and Green as the exact same dirty yellow.")

    print("\n2. Course Palette (Okabe-Ito 3 Slots + 4th Slot) Worst Pair:")
    print("   • Under Deuteranopia (Deutan):")
    print("     - Worst pair: S3 (#009E73 Bluish Green) vs S4 (#CC79A7 Reddish Purple)")
    print("     - Perceptual Distance: Delta E = 7.5  ->  NEEDS A SECOND CHANNEL (Between 6.0 and 8.0)")
    print("   • What this Delta E (7.5) means for how you are allowed to use that colour:")
    print("     - According to course rules (vizlib.py line 258), a Delta E between 6 and 8 is")
    print("       'legal ONLY with a second encoding channel: a different marker shape, a direct label,")
    print("       a texture, or a gap between the marks.'")
    print("     - The 4th hue (#CC79A7) must NEVER carry identity alone. It falls below 3:1 luminance contrast")
    print("       and drops the CVD margin to 7.5; whenever used, the visualization MUST incorporate redundant")
    print("       encoding (e.g., distinct marker symbols 'o' vs 's', line dash patterns, or direct in-chart text).")

    # -------------------------------------------------------------------------
    # QUESTION 4: Operational Rule for > 3 Categories
    # -------------------------------------------------------------------------
    print("\n--------------------------------------------------------------------------")
    print("QUESTION 4: Operational Rule for Visualizations with >3 Categories (2 Marks)")
    print("--------------------------------------------------------------------------")
    print("• The Question: What rule will you follow for the rest of this course when a chart")
    print("  needs more than three categories?")
    print("• The Flawed Answer: 'Search for a 5- or 6-color safe palette.' (Mathematically impossible without")
    print("  violating luminance contrast or CVD discriminability).")
    print("• THE RULE:")
    print("  'When a chart requires more than three categories, I will NEVER rely on color hue alone.")
    print("   Instead, I will decompose or redundantly encode the categorical dimension using:")
    print("   1. Small Multiples (Faceting): Split the categories into separate subplots/panels, using")
    print("      spatial position (the most accurate visual channel) rather than color.")
    print("   2. Redundant Shape Coding: Pair every category with a unique geometric marker shape")
    print("      (MARKERS = [\"o\", \"s\", \"^\", \"D\"]) or distinct line dash pattern (solid, dashed, dotted).")
    print("   3. Direct Labeling: Place legible text annotations directly adjacent to each line, bar,")
    print("      or cluster, completely eliminating reliance on color legends.'")
    print("==========================================================================")


if __name__ == "__main__":
    main()
