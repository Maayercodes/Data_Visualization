# Week 7 — The Dashboard: One Screen, Six Weeks
1. pip install -r requirements.txt (installs pandas, numpy, matplotlib, seaborn, scipy, scikit-learn, plotly)
2. python selfcheck.py && python dashlib.py -> validates environment, loads toolkits, and verifies dashlib helpers
3. python partA_process.py -> audits 14 defects, verifies 23 benchmarks, writes clean/*.csv, partA_audit.txt, partA_decisions.md
4. python partB_charts.py -> produces partB_1.png (Trend), partB_2.png (Composition), partB_3.png (Map), partB_4.png (Relationship) at 300 DPI
5. python partC_interactive.py -> generates partC_interactive.html, partC_default.png (300 DPI), and partC_contract.md
6. python partD_screen.py -> produces partD_screen.png (Executive Dashboard: 5 panels, Simpson's reversal) at 300 DPI
7. Review partE_note.md -> executive note detailing parameter declarations, counterfactual analysis, and ethics clause
8. python partF_audit.py -> runs pixel-level CVD simulations (partF_cvd_*.png) and outputs partF_readers_report.md
9. python package_submission.py -> packages all deliverables into outputs&Results/W7_SUBMISSION.zip
