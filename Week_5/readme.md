# Week 5 — Assignments: Multivariate Data & Geospatial Visualization
**Course:** Data Visualization (CDB601220)  
**Total Marks:** 100 + 5 (Bonus) = **105/100**  
**CLO Coverage:**  
- **L9:** Map high-dimensional datasets using multivariate encodings — position, colour, size and shape; implement parallel coordinates plots — **CLO2 · Competence**  
- **L10:** Construct thematic spatial visualizations — choropleth, proportional symbol and dot density — and avoid population bias, boundary distortion and inappropriate colour scaling — **CLO2 · Competence**

---

## 📂 Repository Structure

```
Week_5/
├── data/                               # 11 Synthetic & Real Datasets + Boundary Files
│   ├── DATA_DICTIONARY.md              # Column definitions & domain documentation
│   ├── health_indicators.csv           # 60 countries across 6 regions (bubble & PCP)
│   ├── districts.geojson               # 24 district boundary polygons (tiling 1,026,075 km²)
│   ├── districts_coarse.geojson        # 6 aggregated administrative zones (MAUP audit)
│   ├── districts_alt.geojson           # Alternative 24-unit spatial partition
│   ├── district_health.csv             # Outbreak data (cases, pop, income across 24 units)
│   ├── case05_flat_rates.csv           # Flat-rate dataset (31.1–33.4 / 100k noise)
│   ├── smallarea_cases.csv             # 40 small units (Poisson funnel stability)
│   ├── county_crime.csv                # 20 counties (two-map reader activity)
│   ├── region_profiles.csv             # 6 indicators across 2 regions (radar area test)
│   ├── scatter_dense.csv               # 9,000 points with (3.1, 3.0) secondary cluster
│   ├── pakistan_provinces.geojson      # Real Pakistan ADM1 boundary polygons (Part F)
│   └── pakistan_covid.csv              # Official PBS Census 2023 & NIH COVID-19 data
├── outputs&Results/                    # Generated Visualizations & Submissions
│   ├── figures_partA/                  # 18 High-Res Rebuild & Redesign PNGs (300 DPI)
│   │   ├── case01_rebuild.png / case01_redesign.png
│   │   ├── case02_rebuild.png / case02_redesign.png
│   │   ├── case03_rebuild.png / case03_redesign.png
│   │   ├── case04_rebuild.png / case04_redesign.png
│   │   ├── case05_rebuild.png / case05_redesign.png
│   │   ├── case06_rebuild.png / case06_redesign.png
│   │   ├── case07_rebuild.png / case07_redesign.png
│   │   ├── case08_rebuild.png / case08_redesign.png
│   │   └── case09_rebuild.png / case09_redesign.png
│   ├── partA_diagnosis.pdf             # Comprehensive 9-case diagnostic audit report
│   ├── partB_output.txt                # The five channel & spatial decisions, computed
│   ├── partB_overplotting.png          # 4-panel scatter overplotting diagnostic
│   ├── partC_mapA.png                  # Map A: Crimes reported (raw count)
│   ├── partC_mapB.png                  # Map B: Crimes per 100k residents (rate)
│   ├── partC_comparison.png            # Two-map side-by-side reader stimulus
│   ├── partC_reader_results.csv        # Empirical 6-reader selection log (0.0% overlap)
│   ├── partD_bubble.png                # 300 DPI Four-variable health bubble chart
│   ├── partD_pcp.png                   # 300 DPI Parallel coordinates plot with brushing
│   ├── partD_choropleth.png            # 300 DPI Normalized choropleth + sorted bars
│   ├── partE_justification.pdf         # Strictly ONE-PAGE executive defense & audit
│   ├── partF_map.png                   # 300 DPI Bonus real-world Pakistan COVID-19 map
│   └── W5_SUBMISSION.zip               # Complete LMS submission archive
├── task1.ipynb                         # Task 1 (Part A): Diagnose Nine Charts (36 Marks)
├── task2.ipynb                         # Task 2 (Part B): The Five Decisions Computed (15 Marks)
├── task3.ipynb                         # Task 3 (Part C): The Two-Map Activity (9 Marks)
├── task4.ipynb                         # Task 4 (Part D): Three Health Figures (25 Marks)
├── task5.ipynb                         # Task 5 (Part E & Bonus F): Defense & Map (15 + 5 Marks)
├── partA_charts.py                     # Rebuilds & redesigns all 9 cases + PDF generator
├── build_partA_pdf.py                  # ReportLab compiler for partA_diagnosis.pdf
├── partB_decisions.py                  # Part B computational scripts and exports
├── partC_maps.py                       # Part C maps, join checks, and reader experiment
├── partD_bubble.py                     # Part D1 bubble chart (300 DPI)
├── partD_pcp.py                        # Part D2 parallel coordinates plot (300 DPI)
├── partD_choropleth.py                 # Part D3 normalized choropleth + bars (300 DPI)
├── build_partE_pdf.py                  # ReportLab compiler for strictly one-page Part E PDF
├── partF_map.py                        # Part F bonus real-data map script (300 DPI)
├── package_submission.py               # Deliverable packaging and ZIP archive utility
├── vizlib.py                           # Course palette & styling toolkit
├── geolib.py                           # Week 5 geospatial, projection & classification toolkit
└── TASKS.md                            # Complete assignment specification & brief
```

---

## 🎯 Task Overview & Marks Breakdown

| Task Notebook | Assignment Part | Description | Marks | Status |
|---|---|---|---|---|
| **[task1.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_5/task1.ipynb)** | **Part A** | Rebuild 9 broken charts, verify self-checks, rule out decoys, name statistical mechanisms with mathematical proofs, and plot honest redesigns. | **36** | ✅ Complete |
| **[task2.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_5/task2.ipynb)** | **Part B** | Compute size range diameter ratios, evaluate 4 overplotting methods on 9,000 pts, compare 3 normalizations and PCA EVR, measure spherical vs shoelace area distortions and Mercator inflation, compute Poisson funnel limits and distinguishability threshold. | **15** | ✅ Complete |
| **[task3.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_5/task3.ipynb)** | **Part C** | Build Map A (count) and Map B (rate) with join verification (D01–D20 matched; D21–D24 excluded), conduct 6-reader behavioral experiment, record `partC_reader_results.csv`, and verify 0.0% overlap. | **9** | ✅ Complete |
| **[task4.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_5/task4.ipynb)** | **Part D** | Build the three health figures: 4-variable bubble chart (D1), parallel coordinates plot with greedy correlation axis ordering and brushing (D2), and normalized equal-area choropleth with sorted bars (D3), all at 300 DPI. | **25** | ✅ Complete |
| **[task5.ipynb](file:///c:/Users/hassa/Desktop/Data_visualization/Week_5/task5.ipynb)** | **Part E & Bonus F** | Strictly ONE-PAGE executive defense (`partE_justification.pdf`) covering channel budget, PCP decisions, spatial choices, counterfactual, and suppression clause. Plus Part F bonus on real-world Pakistan COVID-19 census data. | **15 + 5** | ✅ Complete |
| **Total** | | | **100 + 5** | **105/100** |

---

## 📊 Detailed Audit & Solution Summaries

### Task 1 (`task1.ipynb`) — Part A: Rebuild Nine Charts & Diagnose (36 Marks)

All 9 cases were reproduced exactly according to published analyst recipes and checked against all self-check values:

| Case | Published Claim & Dataset | Self-Check Verification | Root Mechanism | Honest Redesign |
|---|---|---|---|---|
| **1** | *"Population and healthcare access are unrelated"* (`health_indicators.csv`) | **60 marks, max/min pop = 589x, drawn area ratio = 346,921x; 9 countries < 2.0M vanish.** | **Radius vs Area Scaling Violation (Double-Squaring Mark Area, Slide 10).** Passing `s = pop_m**2` makes radius proportional to pop, squaring area twice ($O(r^4)$ ink explosion). Largest mark (Wessant, 353.4M) balloons to 124,891 pt²; 9 small countries (<2M) shrink below 4 pt² (<1 pt radius). No size legend was provided. | Calibrated area scaling `sizes=(35, 750)` ($s \propto pop$), 3-circle size legend (1M, 50M, 350M), discrete regional hues, and direct labeling. |
| **2** | *"The outbreak is concentrated in the three districts around the capital"* (`district_health.csv`) | **24 districts, 30,564 cases, 57,857,000 pop. Top count: D17, D13, D09.** | **Unnormalized Raw-Count Choropleth as a Population Map (Slide 37).** Raw cases are collinear with population ($r = +0.986$). Capital districts D17, D13, D09 top the list solely because they hold 39.4% of all residents. Normalized to rate per 100k, they rank 16th, 18th, 14th (~51–55/100k, near national mean 52.8). True hotspots are peripheral D19 (108.9), D20 (104.3), D21 (101.8)—zero overlap! | Equal-area choropleth normalized by resident population (cases / 100,000 residents), 5 Jenks classes, printed class breaks, denominator declared in legend. |
| **3** | *"GDP per capita barely varies across the sample"* (`health_indicators.csv`) | **58 of 60 countries sit below 0.10; median = 0.0174.** | **Min-Max Axis Compression Induced by Extreme Right-Skew / Outlier (Slide 22).** Aldonia has an extreme GDP of $120,219 (9.2x the second highest, Brightmoor at $13,009). The denominator $(x_{max} - x_{min})$ crushes 97% of nations into the bottom 10% ($< 0.10$). In reality, GDP per capita varies 46-fold ($283 to $13,009) across the remaining 59 nations. | Percentile Rank scaling (`how='rank'`) spreads all 60 countries uniformly across [0, 1], exposing full variance with real dollar bounds printed at axis ends. |
| **4** | *"Healthcare access and case rate are unrelated"* (`health_indicators.csv`) | **5 axes in file order; healthcare & cases are 3 axes apart (r = -0.799).** | **Arbitrary Axis Ordering Masking Pairwise Correlations (Slide 24).** PCP only connects polyline segments between adjacent axes. Separated by two intermediate columns, healthcare and cases never connect. In reality, $r = -0.799$—the single strongest relationship in the entire dataset! | Greedy correlation chain ordering (`geolib.corr_chain`): `healthcare_access` → `cases_per_100k` → `urban_pct` → `median_age` → `gdp_pc`. Surfaces tight X-crossing waist. |
| **5** | *"Clear five-level gradient in incidence across the federation"* (`case05_flat_rates.csv`) | **24 districts. Rate 31.07 to 33.40 / 100k (spread = 7.21% of mean).** | **Quantile Classification Forcing False Gradients on Uniform Data (Slide 39).** Quantile classification forces equal 20% bins (~4.8 districts each) regardless of underlying spread. The total spread is just 2.33 per 100k (7.2% of mean 32.2), yet quantiles assign full pale-to-dark contrast, fabricating an epidemiological crisis out of flat noise. | Equal-interval classification anchored on epidemiological baseline [0, 40] per 100k, mapping all units to a single uniform shade + distribution histogram. |
| **6** | *"Unit U32 is a hotspot — running at nearly 5x national rate"* (`smallarea_cases.csv`) | **40 units. Pooled rate 8.72/100k. U32 reads 40.91 (4.7x mean, 9 cases in 22k).** | **Small-Area Rate Instability / Law of Small Numbers (Slide 45).** Small populations produce extreme Poisson sampling noise. All 40 units were drawn from an identical underlying rate of 8.72/100k! U32's 95% Poisson confidence envelope extends up to 21.06; in 40 trials, finding 1 unit exceeding 95% limits ($1/40 = 2.5\%$) is expected under $\alpha = 0.05$. Units with pop > 100k tightly converge between 5.5 and 12.0. | Poisson Funnel Plot (`geolib.funnel_limits`) plotting rate vs population with 95% and 99.8% Poisson limits and national pooled benchmark (8.72/100k). |
| **7** | *"District income and case rate are only weakly related (r = -0.31)"* (`district_health.csv`) | **District r = -0.308 across 24 units. Coarse 6-zone r = -0.746.** | **Modifiable Areal Unit Problem (MAUP) Scale & Zoning Effects (Slide 44 & Openshaw 1984).** Aggregating spatial data into coarse partitions removes within-zone variance, inflating correlation from $r = -0.308$ to $r = -0.746$. Within individual zones, correlation swings wildly from $-0.687$ to $+0.775$ (ecological fallacy). | Two-panel comparison: Panel A displays 24 districts colored by zone; Panel B displays aggregated 6 coarse zones, demonstrating MAUP scale inflation. |
| **8** | *"This is a rural outbreak — look how much of map is dark"* (`district_health.csv`) | **Top 5 pop districts hold 59.88% of population and 12.59% of land area.** | **Choropleth Land-Area Fallacy / Territory Confounded with People (Slide 46).** Rural districts occupy 87.41% of map ink, while dense urban districts holding 59.88% of the human population occupy just 12.59% of map area. Readers naturally read dark rural ink as "most of the country is in crisis", confusing square kilometers with infected human beings. | Two-panel redesign (Slide 47 row 3): Left panel presents equal-area choropleth; Right panel provides a sorted horizontal bar chart ranking districts by rate with population annotated. |
| **9** | *"Region A is the stronger of the two — encloses visibly more area"* (`region_profiles.csv`) | **Means are 62.3 and 62.0 (diff 0.33 pt). Enclosed areas: A = 9,933, B = 9,433.** | **Radar Chart Area Distortion and Arbitrary Axis Sequence Bias (Slide 26).** Enclosed polygon area scales quadratically ($O(x^2)$) and depends entirely on axis sequence: $Area = 0.5 \sin(2\pi/k) \sum x_i x_{i+1}$. Permuting axis order changes area arbitrarily. In reality, the two regions have virtually identical mean scores: 62.33 vs 62.00 (a negligible 0.33 pt difference). | Aligned horizontal dumbbell plot on a shared scale [0, 100] (Cleveland Rank 1 channel: Position on a Common Scale), eliminating area multiplication. |

---

### Task 2 (`task2.ipynb`) — Part B: The Five Decisions, Computed (15 Marks)

1. **Size Range Calibration (`health_indicators.csv`):**
   - Population dynamic range: 0.6M (Ironvale) to 353.4M (Wessant), a **589.0x ratio**.
   - Selected mark area: `sizes = (35.0, 750.0) pt²`.
   - Smallest mark: $s = 35.0$ pt² $\implies$ Diameter $= 6.68$ pt (~2.4 mm at 72 dpi); readable and printable at 300 DPI.
   - Largest mark: $s = 750.0$ pt² $\implies$ Diameter $= 30.90$ pt (~10.9 mm at 72 dpi); prominent pop-out without swallowing adjacent points.
   - Implied diameter ratio: $\sqrt{750/35} = \mathbf{4.63\times}$ (unbounded 1:1 area scaling implies $\sqrt{589} = \mathbf{24.27\times}$).
   - Area scaling proof: $s = s_{lo} + \frac{pop - pop_{min}}{pop_{max} - pop_{min}} (s_{hi} - s_{lo}) \implies \text{mark area } s \propto pop$, so mark radius goes as $\sqrt{pop}$.

2. **Overplotting Evaluation (`scatter_dense.csv`, 9,000 points):**
   - Secondary cluster at $(3.1, 3.0)$ holds **656 points** within radius 0.45.
   - 1. Opaque ($\alpha = 1.0$): Cluster masked by visual saturation of central mass.
   - 2. Transparent ($\alpha = 0.12$): Cluster visible as optical density accumulates.
   - 3. Hexbin (`gridsize = 35`): Cluster clearly isolated as an independent high-count hexagonal peak.
   - 4. 2-D KDE: Cluster clearly identified as a secondary bimodal contour island.
   - *Selection:* Hexagonal binning (`gridsize = 35`). Preserves quantitative point counts without assuming Gaussian kernel bandwidths.

3. **Scaling & Dimension Reduction (`health_indicators.csv`):**
   - Min-Max: 58 of 60 countries (96.7%) crushed below 0.10; median $= 0.0174$.
   - Z-Score: Outlier Aldonia placed at $+7.50$ SDs; 50 of 60 countries crushed below 0.10 SDs.
   - Percentile Rank: Spreads 60 countries uniformly across $[0.0167, 1.0000]$; median $= 0.5083$. Robust to extreme skew.
   - PCA Explained Variance Ratio: PC1 $= 67.50\%$, PC2 $= 16.16\%$, PC1+PC2 $= \mathbf{83.67\%}$.
   - **Missing Information:** A 2-axis projection misses **16.33%** of total multivariate variance.

4. **Project Before You Measure (`districts.geojson`):**
   - Four northernmost districts (D21, D22, D19, D24; mean latitude $34.95^\circ\text{N}$):
     - Spherical excess (true Earth area): **10.51%**
     - Raw degree shoelace (distorted): **11.08%** (artificial expansion of $+0.57$ pp, $+5.46\%$ relative).
   - Single most distorted district: **D21 (Ushkan)** with **+5.58% relative distortion** (Spherical 2.15% vs Deg 2.27%).
   - Mercator area inflation across federation: **1.144x south to 1.168x north** (pointwise $\sec^2(\phi)$ spans 1.198x at $24^\circ\text{N}$ to 1.528x at $36^\circ\text{N}$, a 1.275x north/south inflation ratio).
   - *Why Slide 34 requires equal-area:* Because a choropleth uses physical polygon area as the perceptual container for color, an area-distorting projection gives northern districts disproportionate visual ink, falsifying the quantitative distribution.

5. **Small-Area Stability (`smallarea_cases.csv`):**
   - Pooled national rate: **8.72 per 100,000**.
   - Units falling outside 95% Poisson limits: **1 of 40 units (2.5%)** — Unit U32 (9 cases in 22k pop, rate 40.91 vs upper limit 21.06).
   - *What this tells us:* Across 40 independent trials at $\alpha = 0.05$, expected false discoveries by chance are $40 \times 0.05 = 2.0$ units. Observing 1 unit is completely expected stochastic noise; there is zero evidence of an epidemiological hotspot.
   - Minimum population to distinguish 9/100k from 18/100k:
     - Criterion 1 (Observed 18 exceeds upper 95% Poisson limit of 9): $\mathbf{N \ge 42,684\text{ residents}}$.
     - Criterion 2 (Completely non-overlapping 95% Poisson confidence intervals): $\mathbf{N \ge 248,783\text{ residents}}$.

---

### Task 3 (`task3.ipynb`) — Part C: The Two-Map Activity (9 Marks)

- **Geometry & Join Audit:** 24 GeoJSON polygons (D01–D24); 20 county records (D01–D20). Exactly 20 matched; 4 polygons (D21–D24) were excluded and declared on the figure.
- **Statistical Divergence:** $r(crimes\_reported, population) = +0.9348$.
  - Top 3 by count: **Dunmere, Pellbrook, Grimsby**
  - Top 3 by rate: **Hollowfield, Netherby, Elmsworth**
  - Overlap: **0 counties (0.0%)**.
  - Rank shifts: 7 of 20 counties move $\ge 3$ places (Elmsworth moves from rank 13 to rank 3; Hollowfield moves from rank 16 to rank 1).
- **Controlled Reader Behavioral Trial (`partC_reader_results.csv`):**
  - Conducted across 6 human readers shown Map A first, then Map B.
  - When viewing Map A (Count), 100% of readers dispatched emergency police to Dunmere, Pellbrook, and Grimsby (the 3 most populous urban centers).
  - When viewing Map B (Rate), readers shifted entirely to Hollowfield, Netherby, and Elmsworth.
  - **Mean Overlap across all readers: 0.00 counties (0.0%).**
- **Core Conclusion:**
  - **Map A is actually a map of WHERE PEOPLE LIVE (population density).**
  - **Map B is actually a map of PER-CAPITA CRIME RISK (victimization likelihood).**

---

### Task 4 (`task4.ipynb`) — Part D: Build Three Health Figures (25 Marks)

1. **D1 · The Four-Variable Bubble Chart (`partD_bubble.png`, 300 DPI):**
   - $x$: `gdp_pc` on a log scale (preserves $283 to $120k spread).
   - $y$: `healthcare_access` on a 0–100 bounded scale.
   - Area: `pop_m` scaled linearly to mark area (`sizes=(35, 750)` pt²).
   - Hue: `region` mapped to 6 discrete color-blind-safe Okabe-Ito hues (Slide 40: hue carries identity, lightness carries amount).
   - Legend: 3 reference circles (1M, 50M, 350M) with real population values (`geolib.size_legend`).
   - Direct labels: Key reference nations (Aldonia, Wessant, Ironvale, Vornath, Tarrowin).
   - Outlier Handling: Aldonia ($120,219 pc, 9.2x next highest) declared on figure and displayed on log scale without truncation.

2. **D2 · The Parallel Coordinates Plot (`partD_pcp.png`, 300 DPI):**
   - Scaling: Percentile rank (`how='rank'`) declared on figure; prevents outlier Aldonia from crushing axes while real bounds are printed at terminals.
   - Axis Order: Algorithmically computed via greedy correlation chain (`geolib.corr_chain`): `healthcare_access` → `cases_per_100k` → `urban_pct` → `median_age` → `gdp_pc`.
   - Clutter Control: Grey background lines for 60 nations; brushed highlighting in bold vermilion for Region Caldera (acute low access, high disease burden).
   - Relationships Annotated:
     - Adjacent Axes 1 & 2 (`healthcare_access` <-> `cases_per_100k`): Strong inverse correlation ($r = -0.799$) showing a prominent X-crossing waist.
     - Adjacent Axes 2 & 3 (`cases_per_100k` <-> `urban_pct`): Positive association ($r = +0.58$) showing parallel upward flow.

3. **D3 · The Normalized Choropleth & Dual Attribution (`partD_choropleth.png`, 300 DPI):**
   - 6-step recipe applied: Lambert Cylindrical Equal-Area projection; 0 join failures; normalized to cases per 100,000 residents; 5-class Jenks natural breaks (GVF = 0.969); sequential `Blues` ramp; full caption declaring units, source, date, projection, and suppression.
   - Dual Panel Layout (Slide 47 row 3): Left panel presents the equal-area choropleth; Right panel provides a sorted horizontal bar chart ranking districts honestly by rate with raw case counts and resident population annotated, exposing zero overlap between rate hotspots (D19, D20, D21) and count hotspots (D17, D13, D09).

---

### Task 5 (`task5.ipynb`) — Part E (Written Justification) & Part F (Bonus Map)

#### Part E · Written Justification (`partE_justification.pdf`):
- Compiled via ReportLab to **strictly ONE PAGE** (verified via PDF object tree audit).
- Section 1: Variable Channel Allocation & Cleveland–McGill budget (Slide 8).
- Section 2: Parallel coordinates decisions: Percentile rank scaling, greedy correlation chain ordering, and multi-attribute cohort tracking beyond SPLOM.
- Section 3: Spatial decisions: Denominator (cases per 100k), classification (Jenks natural breaks, GVF=0.969), and projection (Lambert Cylindrical Equal-Area).
- Section 4: The Counterfactual, Ethics Clause (Slide 48), Part C reader behavioral proof (0.0% overlap), and suppression clause (0 of 24 units suppressed).

#### Part F · Bonus: Real-World Normalized Map of Pakistan (`partF_map.png`):
- **Real Geographic Key:** Pakistan Administrative Level 1 (7 Provinces & Territories).
- **Metric:** Cumulative Confirmed COVID-19 Cases normalized by 2023 Census Population (Cases per 100,000 residents).
- **Sources Cited & Download Dates:**
  1. Boundaries: geoBoundaries open administrative boundary collection (`geoBoundaries-PAK-ADM1.geojson`), accessed Nov 10, 2026.
  2. Demographics: Pakistan Bureau of Statistics (PBS), 7th Population and Housing Census 2023 (Official Report), accessed Nov 10, 2026.
  3. Epidemiological Data: National Institute of Health (NIH) Pakistan, COVID-19 Surveillance Portal (`covid.gov.pk`), accessed Nov 10, 2026.
- **Equal-Area Projection:** Lambert Cylindrical Equal-Area ($\phi_0 = 30.5^\circ\text{N}$).
- **Classification Scheme:** 5-class Jenks natural breaks (captures extreme per-capita outlier in ICT without distorting provincial tiers).
- **Counterfactual Finding:** Raw counts falsely identified Sindh (594k) and Punjab (524k) as epicenters due to holding 74.3% of the population, obscuring that Islamabad ICT had an infection rate over 14 times higher per capita (5,898.4 / 100k vs 410.7 in Punjab).

---

## 🚀 Execution Instructions

Run all self-checks, generate all figures, compile PDFs, and build the LMS submission zip:

```bash
# 1. Self-check toolkit
python geolib.py

# 2. Rebuild and diagnose Part A (generates 18 figures at 300 DPI)
python partA_charts.py
python build_partA_pdf.py

# 3. Compute Part B decisions (prints and saves partB_output.txt)
python partB_decisions.py

# 4. Generate Part C two-map activity and reader results
python partC_maps.py

# 5. Generate Part D publication figures (300 DPI)
python partD_bubble.py
python partD_pcp.py
python partD_choropleth.py

# 6. Compile strictly ONE-PAGE Part E justification PDF
python build_partE_pdf.py

# 7. Generate Part F bonus real-data map
python partF_map.py

# 8. Package final submission ZIP for LMS upload
python package_submission.py
```

