# Part C — Executive Briefing Note: Reliability Budget Allocation

**To:** The Board of Directors, National Grid Authority  
**From:** Principal Data Analyst & Grid Visualization Lead  
**Date:** November 2026  
**Subject:** Capital Reliability Budget Allocation: Resolving the Spatial Service Quality Dilemma  

---

### 1. Executive Summary & Core Message
**Supply is least reliable not where raw feeder interruptions are highest, but in districts D12 (Lashkar, 50.9 outages/1k households), D11 (Kotla, 50.8), and D13 (Mehrabad, 50.3); capital reinforcement must target these high-failure corridors rather than large metropolitan centers whose raw outage counts reflect population size rather than grid fragility.**

---

### 2. Methodological Decisions & Parameter Declarations

| Parameter | Value / Choice | Technical & Analytical Justification |
|---|---|---|
| **Quantity & Denominator** | Interruptions per 1,000 billed domestic connections (`households`) | Raw interruption counts scale almost perfectly with customer base ($r = +0.991$). Normalizing by billed households isolates genuine feeder unreliability from sheer scale ($r = +0.175$). Denominator is explicitly printed in words on the chart axis and map legend. |
| **Data Repairs** | D21 (`Ushkan`) households corrected to 182,000; D11 (`Kotla City`) dropped | Eliminates data entry error (182 vs 182,000), restoring national household sum to 8,908,512 and persons/household to 5.94 (valid range 5.70–7.36). Preserves exact national count of 388,879 outages across 24 unique districts. |
| **Spatial Projection** | Albers Equal-Area Conic (`geolib.equal_area_xy`) | In thematic choropleth maps, polygon area acts as an visual channel. An area-distorting projection (e.g. Mercator) inflates northern districts by over 30%, violating Tufte's Lie Factor principle. |
| **Classification Scheme** | 5-Class Natural Breaks (`Jenks`, `geolib.breaks`) | Natural breaks partition variance by minimizing within-class variance and maximizing between-class variance. Class edges: `[30.4, 33.5, 36.2, 42.7, 45.8, 50.9]` interruptions per 1,000 households. |
| **Colormap** | Sequential Single-Hue (`PuBu`, light-to-dark blue) | Perceptually uniform, color-vision-deficiency (CVD) safe, and adheres to the dark-means-more convention (Week 3/5). Rainbow palettes are strictly avoided. |
| **Dual Presentation** | Linked Map + Sorted Horizontal Bar Chart | Solves the spatial bias dilemma (Week 5): the 5 most populous districts hold **59.9% of the population** but occupy only **12.6% of the federation's land**. A map alone gives 60% of the people one-eighth of the ink; the aligned sorted bar chart guarantees equal visual weight for every district with a true zero baseline. |
| **National Benchmark** | 43.7 interruptions / 1,000 households | National pooled rate ($\Sigma \text{outages} / \Sigma \text{households} \times 1,000$) provides a clear, un-gamed reference line separating above-average from substandard grid performance. |

---

### 3. The Counterfactual: The Raw-Count Trap

If the Board allocated the reliability budget according to raw interruption counts, funds would flow directly to:
1. **D17 (Qilabad):** 63,237 outages (Rank #1)
2. **D13 (Mehrabad):** 55,879 outages (Rank #2)
3. **D24 (Zhobara):** 43,710 outages (Rank #3)

**Why the raw count lies:**  
The correlation between raw outages and households is $r = \mathbf{+0.991}$. Raw counts do not measure grid decrepitude; they measure city size.
- **D17 Qilabad** has an interruption rate of **40.4 per 1,000 households** — which is **better than the national average (43.7)**!
- **D24 Zhobara** has an interruption rate of **42.5 per 1,000 households** — also **better than the national average**!

When normalized by customer base, the genuine service crisis emerges:
1. **D12 (Lashkar):** **50.9** per 1,000 households (Rank #1 in failure rate; Rank #14 in raw count)
2. **D11 (Kotla):** **50.8** per 1,000 households (Rank #2 in failure rate; Rank #4 in raw count)
3. **D13 (Mehrabad):** **50.3** per 1,000 households (Rank #3 in failure rate; Rank #2 in raw count)

**The Critical Board Finding — District D13 (Mehrabad):**  
Across the entire federation, **exactly 1 district appears on both top-3 lists: D13 Mehrabad**. Mehrabad is the federation's second-largest population center (1,110,000 households) AND suffers the third-worst failure rate in the country. It represents the highest concentration of unserved consumer hours and must be the primary anchor of the capital reliability program.

---

### 4. Ethics and Budgetary Reallocation Clause

Allocating capital on raw counts creates a regressive spatial subsidy:
- It channels capital into large metropolitan centers (D17, D24) that already enjoy above-average reliability, simply because their large populations generate high aggregate numbers.
- In doing so, it **takes capital away from D12 Lashkar and D11 Kotla** — rural and semi-urban feeder corridors where individual households suffer **26% higher outage frequencies** than residents of Qilabad.

**Policy Directive for the Board:**  
We recommend a two-tiered capital allocation:
1. **60% Targeted Systemic Rehabilitation:** Dedicated to **D13 (Mehrabad)** to resolve severe high-volume feeder degradation.
2. **40% Equity Hardening Grants:** Ring-fenced exclusively for **D12 (Lashkar)** and **D11 (Kotla)** to rebuild high-failure rural distribution lines that would be entirely defunded under a raw-count metric.

