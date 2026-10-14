"""
partB_lie_factor.py — Tufte's Lie Factor audit computed in Python.
Course: Data Visualization (CDB601220) — Week 3

Answers all 5 questions from the brief:
  Q1. Lie Factor table for graphics A-E (5 marks)
  Q2. Identification of the honest graphic and audit of errors (3 marks)
  Q3. 2D ink dimension justification (3 marks)
  Q4. Understated charts (LF < 1) distortion analysis (2 marks)
  Q5. Dual-axis Chart F audit & underlying reality (2 marks)
"""

from __future__ import annotations

import os
import sys

# Ensure UTF-8 output on Windows consoles
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

import pandas as pd
from vizlib import lie_factor, lie_verdict


def run_audit():
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "case07_lie_factor.csv")
    df = pd.read_csv(csv_path)

    output_lines = []

    def log(msg=""):
        print(msg)
        output_lines.append(msg)

    log("==========================================================================================")
    log("PART B: LIE FACTOR AUDIT (TUFTE, 1983) — COMPUTED IN PYTHON")
    log("==========================================================================================\n")

    log("Formula:")
    log("  Data Effect    = (Data_Final - Data_Initial) / Data_Initial")
    log("  Graphic Effect = (Ink_Final / Ink_Initial)^ink_dimension - 1.0")
    log("  Lie Factor     = Graphic Effect / Data Effect")
    log("  Tufte Criteria : 0.95 to 1.05 = Honest; > 1.05 = Exaggerates; < 0.95 = Understates\n")

    # -------------------------------------------------------------------------
    # QUESTION 1: Table of Graphics A-E
    # -------------------------------------------------------------------------
    log("------------------------------------------------------------------------------------------")
    log("QUESTION 1: Audit Table for Published Graphics A-E (5 Marks)")
    log("------------------------------------------------------------------------------------------")

    header = f"{'ID':<3} | {'Subject':<30} | {'Data Range':<14} | {'Data Eff':<9} | {'Ink Range (Unit, Dim)':<24} | {'Graph Eff':<9} | {'Lie Factor':<10} | {'Verdict':<18}"
    log(header)
    log("-" * len(header))

    results = []
    for _, r in df.iterrows():
        lf, de, ge = lie_factor(
            r["value_start"], r["value_end"],
            r["ink_start"], r["ink_end"],
            ink_dimension=int(r["ink_dimension"])
        )
        verdict_str = lie_verdict(lf)
        data_str = f"{r['value_start']:.1f} -> {r['value_end']:.1f}"
        ink_str = f"{r['ink_start']:.1f} -> {r['ink_end']:.1f} {r['ink_unit']} (D={int(r['ink_dimension'])})"

        results.append({
            "id": r["chart_id"],
            "subject": r["subject"],
            "data_start": r["value_start"],
            "data_end": r["value_end"],
            "data_eff": de,
            "ink_start": r["ink_start"],
            "ink_end": r["ink_end"],
            "dim": int(r["ink_dimension"]),
            "unit": r["ink_unit"],
            "graph_eff": ge,
            "lf": lf,
            "verdict": verdict_str,
            "desc": r["how_the_graphic_encodes_it"]
        })

        row_str = f"{r['chart_id']:<3} | {r['subject']:<30} | {data_str:<14} | {de:>+8.3f}  | {ink_str:<24} | {ge:>+8.3f}  | {lf:>10.2f} | {verdict_str:<18}"
        log(row_str)

    log("-" * len(header))
    log()

    # -------------------------------------------------------------------------
    # QUESTION 2: The Honest Chart & Auditing the Other Four
    # -------------------------------------------------------------------------
    log("------------------------------------------------------------------------------------------")
    log("QUESTION 2: Exactly One Is Honest — Breakdown of All Five Graphics (3 Marks)")
    log("------------------------------------------------------------------------------------------")
    log("• HONEST GRAPHIC:")
    log("  Chart C (Export earnings):")
    log("    - Data rises from $25.0B to $30.0B (+20.0% data effect).")
    log("    - Ink bars grow from 5.0 cm to 6.0 cm from zero baseline (+20.0% graphic effect).")
    log("    - Lie Factor = 1.00 (Perfect compliance with Tufte's 0.95-1.05 range).")
    log("    - Encoding Integrity: Bar lengths are strictly proportional to numerical magnitudes from a shared origin.")
    log()
    log("• WHAT THE OTHER FOUR DO WRONG:")
    log("  1. Chart A (Corporate tax rate — LF = 75.00, Exaggerates 75x):")
    log("     - Flaw: Truncated Baseline (Broken Scale). Bars start at 29.6% instead of zero.")
    log("     - Ink Encoding: Only bar tips (0.4% vs 2.4% above baseline) are rendered (4.0 mm to 24.0 mm).")
    log("     - Consequence: A minor +6.7% tax increase is displayed as a massive +500.0% physical growth (6-fold).")
    log()
    log("  2. Chart B (Federal health budget — LF = 2.50, Exaggerates 2.5x):")
    log("     - Flaw: Uncorrected 2D Icon Area Scaling.")
    log("     - Ink Encoding: A coin icon is scaled 1.5x in both height and width.")
    log("     - Consequence: A +50.0% budget rise produces an ink area expansion of 1.5^2 - 1 = +125.0%.")
    log()
    log("  3. Chart D (Air-pollution index — LF = 0.25, Understates 4x):")
    log("     - Flaw: Compressed Scale / Elevated Baseline.")
    log("     - Ink Encoding: A +50.0% jump in air pollution (100 to 150 AQI) only yields a +12.5% bar height increase (8 to 9 cm).")
    log("     - Consequence: Severe environmental pollution deterioration is minimized to an imperceptible tick.")
    log()
    log("  4. Chart E (City population — LF = 5.00, Exaggerates 5x):")
    log("     - Flaw: Radius-Encoded Bubble Chart.")
    log("     - Ink Encoding: Circle radius was mapped linearly to population (r_end / r_start = 8.0 / 2.0 = 4.0x).")
    log("     - Consequence: Because circle area scales quadratically (Area = π·r^2), a +300.0% (4x) population rise")
    log("       occupies 4^2 = 16x ink area (+1500.0% graphic effect), exaggerating the real growth by 500%.")
    log()

    # -------------------------------------------------------------------------
    # QUESTION 3: The Need for ink_dimension = 2
    # -------------------------------------------------------------------------
    log("------------------------------------------------------------------------------------------")
    log("QUESTION 3: Graphics Requiring ink_dimension = 2 & What Fails If Left at 1 (3 Marks)")
    log("------------------------------------------------------------------------------------------")
    log("• Identified Graphics: Chart B (Coin Icon) and Chart E (Bubble Chart).")
    log("• Why ink_dimension = 2 is required:")
    log("  The human visual system decodes two-dimensional pictorial glyphs, icons, and bubbles by perceived surface")
    log("  area, not by one-dimensional diameter or height.")
    log("• One-Sentence Explanation of What Goes Wrong If Left at 1:")
    log("  'If ink_dimension is left at 1 for an area-encoded graphic, the calculation measures only linear height/radius")
    log("  and completely ignores the quadratic growth of ink on the canvas (Area proportional to scale^2), causing a")
    log("  massively distorted graphic (e.g. Chart E's 16x ink expansion) to falsely register as an honest Lie Factor of 1.0.'")
    log()

    # -------------------------------------------------------------------------
    # QUESTION 4: Understated Charts (LF < 1) & Who Benefits
    # -------------------------------------------------------------------------
    log("------------------------------------------------------------------------------------------")
    log("QUESTION 4: Why Understated Charts (LF < 1) Are Distortions & Who Benefits (2 Marks)")
    log("------------------------------------------------------------------------------------------")
    log("• Why an understated chart is still a serious distortion:")
    log("  Tufte's graphical integrity principle requires that variation in the graphic must match variation in the data.")
    log("  An understated chart (such as Chart D with LF = 0.25) suppresses data dynamics, misleading the reader into")
    log("  believing a substantial real-world change (+50% increase in hazardous air pollutants) is negligible.")
    log("  Suppressing an alarming trend is just as dishonest and dangerous as fabricating an artificial spike.")
    log("• Who benefits from it:")
    log("  Incumbent regulatory agencies, municipal authorities, polluting industrial corporations, or political bodies")
    log("  responsible for public health and environmental standards benefit directly by concealing regulatory failures,")
    log("  quelling civic alarm, and evading accountability or legal sanctions.")
    log()

    # -------------------------------------------------------------------------
    # QUESTION 5: Chart F (Dual-Axis Chart Audit)
    # -------------------------------------------------------------------------
    log("------------------------------------------------------------------------------------------")
    log("QUESTION 5: Chart F (Dual-Axis Chart) Audit & Underlying Reality (2 Marks)")
    log("------------------------------------------------------------------------------------------")
    log("• Why Lie Factor CANNOT be computed for Chart F:")
    log("  Tufte's Lie Factor formula fundamentally assumes that a graphic encodes a single physical quantity against")
    log("  an objective, common scale with a fixed origin/baseline, or evaluates a well-defined percentage change.")
    log("  Chart F plots two independent series (Revenue and Cost) on two separate, arbitrary affine coordinate systems")
    log("  (Left Y: [50, 80], Right Y: [40, 56]). The vertical ink distance between the two lines, their slopes, and")
    log("  their intersection point are mathematical artifacts of the independently chosen axis min/max values.")
    log("  Because the visual relationship changes arbitrarily by adjusting either axis window, the 'effect shown in the")
    log("  graphic' has no objective mathematical numerator — making Lie Factor strictly undefined.")
    log()
    log("• What the data in case07_dual_axis_series.csv ACTUALLY shows:")
    log("  Revenue exceeded Cost in EVERY SINGLE MONTH without exception:")
    log("    - Jan: Revenue 52M vs Cost 44M -> Profit = +8M PKR")
    log("    - Feb: Revenue 58M vs Cost 46M -> Profit = +12M PKR")
    log("    - Mar: Revenue 61M vs Cost 47M -> Profit = +14M PKR")
    log("    - Apr: Revenue 66M vs Cost 49M -> Profit = +17M PKR")
    log("    - May: Revenue 71M vs Cost 51M -> Profit = +20M PKR")
    log("    - Jun: Revenue 78M vs Cost 53M -> Profit = +25M PKR")
    log("  ShaheenGo NEVER operated at a loss. Net monthly profit expanded continuously by +212.5% from 8M to 25M PKR.")
    log("==========================================================================================")

    # Write printed output to partB_output.txt
    txt_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "partB_output.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))
    print(f"\nPrinted output saved to: {txt_path}")


if __name__ == "__main__":
    run_audit()
