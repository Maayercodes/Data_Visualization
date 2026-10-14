# Week 3 — Assignments: Matplotlib & Seaborn
**Course:** Data Visualization (CDB601220)  
**Total Marks:** 100 + 5 (Bonus)  
**CLO Coverage:**  
- **L5:** Use Python for basic static chart generation — CLO1 (Competence)  
- **L6:** Create statistical charts for data exploration — CLO2 (Competence)

---

## 📁 Repository Structure

```
Week_3/
├── data/                               # 10 Datasets & Data Dictionary
│   ├── DATA_DICTIONARY.md
│   ├── case01_helmet_rickshaw.csv
│   ├── case02_chai_quizzes.csv
│   ├── case03_aqi_monitors.csv
│   ├── case04_quartet_depts.csv
│   ├── case05_same_stats_shapes.csv
│   ├── case06_sensor_matrix.csv
│   ├── case07_dual_axis_series.csv
│   ├── case07_lie_factor.csv
│   ├── vitals_10k.csv
│   └── ward_los_wide.csv
├── outputs&Results/                    # Generated Visualizations & Exported Documents
│   ├── partA_diagnosis.pdf             # Comprehensive 9-case diagnostic audit report
│   ├── partB_output.txt                # Tufte's Lie Factor printed output & tables
│   ├── partC_palette.png               # 4-condition CVD swatch comparison sheet
│   ├── partD_figure.png                # 300 DPI 2x2 clinical review figure
│   ├── partE_justification.pdf         # Strictly ONE-PAGE written justification
│   ├── popout_panels.png               # Stimulus panels for preattentive experiment
│   ├── popout_chart.png                # Timing strip plot chart (n = 5 participants)
│   ├── W3_SUBMISSION.zip               # Complete LMS submission archive
│   └── figures_partA/                  # High-res individual rebuilds & redesigns
├── task1.ipynb                         # Task 1 (Part A): Diagnose Nine Misleading Charts (36 Marks)
├── task2.ipynb                         # Task 2 (Part B): Lie Factor Audit in Python (15 Marks)
├── task3.ipynb                         # Task 3 (Part C): Prove the Palette CVD Simulation (9 Marks)
├── task4.ipynb                         # Task 4 (Part D): Build the Clinical Review Figure (25 Marks)
├── task5.ipynb                         # Task 5 (Part E & Bonus): Written Defense & Popout Experiment (15+5 Marks)
├── vizlib.py                           # Course Palette, CVD & Lie Factor Toolkit
└── readme.md                           # Documentation & Solution Guide
```

---

## 📋 Task Overview & Marks Breakdown

| Task Notebook | Assignment Part | Description | Marks | Status |
|---|---|---|---|---|
| **[task1.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_3/task1.ipynb)** | **Part A** | Rebuild 9 misleading charts, identify decoys, name statistical mechanisms, and plot honest redesigns. | **36** | ✅ Complete |
| **[task2.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_3/task2.ipynb)** | **Part B** | Tufte's Lie Factor audit in code (Graphics A–E), 2D ink dimension justification, understated charts, and dual-axis audit (Chart F). | **15** | ✅ Complete |
| **[task3.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_3/task3.ipynb)** | **Part C** | Machado et al. (2009) CVD simulation (Deutan, Protan, Tritan), OKLab $\Delta E$ distance audit, usage rule for 4th color (#CC79A7), and operational rule for $>3$ categories. | **9** | ✅ Complete |
| **[task4.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_3/task4.ipynb)** | **Part D** | 2×2 clinical review figure (`vitals_10k.csv`): ward standardization, date parsing, BMI sentinels, HR fault exclusions, systolic bimodality, log LOS boxplot, hemodynamic scatter, and masked heatmap. | **25** | ✅ Complete |
| **[task5.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_3/task5.ipynb)** | **Part E & Bonus** | Single-page defense, parameter choices, cleaning audit log, mandatory ethics clause & symmetry test. Plus Week 1 popout experiment ($n = 5$ timing trials & strip plot). | **15 + 5** | ✅ Complete |
| **Total** | | | **100 + 5** | **105/100** |

---

## 🔍 Detailed Task Summaries

### Task 1 (`task1.ipynb`) — Part A: Diagnose Nine Charts (36 Marks)
1. **Case 1 (Helmet Safety):** Simpson's Paradox. Motorway trips account for 85.0% of Premium trips vs 3.3% of Standard trips. Disaggregated by road type, Premium is **25%–28% safer** on every road. (Self-check: Standard 2.15, Premium 5.40).
2. **Case 2 (Chai vs Quizzes):** Scale Confounder. Campus enrollment expanded by 206% (1,765 to 5,406). Per-capita standardization collapses correlation from **$r = 0.98$ to $r = 0.29$**. (Self-check: $r = 0.98$).
3. **Case 3 (Lahore Smog Plan):** Monitor Attrition Bias. All 6 Industrial stations (mean AQI 322.0) went offline on Day 61. Continuous stations saw flat AQI. (Self-check: 202 to 137, 32% fall).
4. **Case 4 (Anscombe's Quartet):** Loss of Bivariate Geometry. Four distinct geometries (linear, quadratic curve, outlier line, leverage cluster) hide behind identical statistics (Mean 18.00 / 14.50, $r = 0.816$, slope = 0.250).
5. **Case 5 (Datasaurus Dozen):** Moment Underdetermination (Matejka & Fitzmaurice, 2017). Five distinct shapes (line, ring, star, two clusters, X) share exact same moments (Mean 48.00 / 63.00, SD 12.00 / 15.00, $r = 0.420$).
6. **Case 6 (Sensor Matrix):** Corrupt Outlier + Drawing Errors. Row 0 data-entry error (creatinine 1050 µmol/L, HbA1c 15.8%) inflated correlation from **-0.004 to 0.77**. Drawing flawed with `Reds`, uncentered scale, and duplicate triangles.
7. **Case 7 (ShaheenGo Dual-Axis):** False Crossover Artifact. Independent y-axes ([50, 80] vs [40, 56]) manufactured false loss. Revenue strictly exceeded cost every month (+8M to +25M profit).
8. **Case 8 (Three Bin Widths):** Bias-Variance Sensitivity. bins=3 oversmooths bimodality; bins=400 creates integer noise; bins=45 / Freedman-Diaconis ($h = 3.8$ mmHg) correctly reveals clinical bimodality (~120 and ~165 mmHg).
9. **Case 9 (SpO2 Ceiling):** KDE Boundary Spill. Gaussian kernel tails spill past hard physical ceiling of 100% SpO2 (raw data maximum is strictly 100%).

---

### Task 2 (`task2.ipynb`) — Part B: Lie Factor Audit (15 Marks)
- **Audit Table:**
  - Chart A: $LF = 75.00$ (Exaggerates 75x — truncated baseline at 29.6%).
  - Chart B: $LF = 2.50$ (Exaggerates 2.5x — uncorrected 2D icon scaling).
  - **Chart C: $LF = 1.00$ (Honest — bar lengths scale linearly from zero baseline).**
  - Chart D: $LF = 0.25$ (Understates 4x — compressed scale conceals 50% pollution spike).
  - Chart E: $LF = 5.00$ (Exaggerates 5x — bubble radius mapped linearly; area scales quadratically).
- **Ink Dimension 2:** Required for Charts B and E because visual perception processes surface area ($A \propto r^2$).
- **Chart F:** Lie Factor cannot be computed because dual independent affine axes ($y' = ay + b$) make visual distance mathematically arbitrary. Data shows continuous profitability (+8M to +25M PKR).

---

### Task 3 (`task3.ipynb`) — Part C: Prove the Palette (9 Marks)
- **tab10 Failure:** S3 (Green) vs S4 (Red) collapses to $\Delta E = 4.1$ under Deuteranopia (**FAILS**); S2 (Orange) vs S3 (Green) collapses to $\Delta E = 0.7$ under Protanopia (**FAILS**).
- **Course Palette:** S3 (#009E73) vs S4 (#CC79A7) collapses to $\Delta E = 7.5$ under Deuteranopia (**Needs a second channel**).
- **Rule for $>3$ Categories:** Never rely on color alone. Use Small Multiples (faceting), redundant marker shapes (`MARKERS = ['o', 's', '^', 'D']`), and direct text labels.

---

### Task 4 (`task4.ipynb`) — Part D: Clinical Review Figure (25 Marks)
- **Cleaned Data:** 12 ward spellings conformed to 4; 3 date formats normalized; 486 BMI sentinels (999/0) set to NaN (mean: 66.18 $\to$ 27.35 kg/m²); 37 HR faults removed (mean: 78.83 $\to$ 78.05 bpm, $n = 9,963$).
- **2×2 Figure:**
  - Panel 1: Systolic BP distribution with declared `bin_width = 3.0 mmHg` (36 bins) + KDE.
  - Panel 2: Ward length of stay box plot on `log10` scale, sorted by median.
  - Panel 3: Systolic vs Diastolic BP hemodynamic scatter ($r = 0.89$, $\alpha = 0.30$).
  - Panel 4: Annotated masked correlation heatmap (RdBu_r, vmin=-1, vmax=1), excluding derived MAP.

---

### Task 5 (`task5.ipynb`) — Part E & Bonus: Justification & Popout Experiment (15 + 5 Marks)
- **Part E:** Complete written defense, parameter justifications, and mandatory ethics clause:
  > *"Readings above 250 bpm were removed as device faults (n = 29, with 8 disconnection zero-readings also excluded; total n = 37). Mean heart rate moves from 78.83 to 78.05 bpm. The figure was also produced without the exclusion; it is in the appendix."*
- **Bonus Experiment:**
  - Panel 1 (No channel): 14.32s (serial search).
  - Panel 2 (Colour only): 1.50s (preattentive pop-out).
  - Panel 3 (Size only): 4.82s (intermediate search).
  - Panel 4 (Colour + Shape): 1.48s (redundant coding).
  - *Conclusion:* Colour is fastest; unencoded is slowest; redundant coding incurs zero speed penalty.

---

## 🛠️ Requirements & Environment

Python 3.9+ with standard scientific libraries:
```bash
pip install pandas numpy matplotlib seaborn scipy reportlab nbformat nbconvert
```
Every notebook can be opened and re-executed directly in VS Code or Jupyter Lab.
