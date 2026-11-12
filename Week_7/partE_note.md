# Part E — Executive Briefing Note: The Board Dashboard & Infrastructure Siting

**To:** The Executive Board, Federal Transit Authority  
**From:** Principal Transport Data Scientist & Dashboard Architect  
**Date:** November 2026  
**Subject:** Integration Checkpoint: Resolving Punctuality Reversal, Farebox Yield, and Corridor Allocation  

---

### 1. The Core Finding & Intended Readers
**While published headline punctuality improved by +1.73 percentage points, service reliability actually deteriorated across every individual transit mode (within-mode change = −1.10 pts); the headline gain is an arithmetic artifact of rapid passenger modeshift into high-frequency Metro (+99.5% ridership), which also increased farebox revenue by +26.9% due to premium rail fares (48.3 vs 26.1 PKR/trip) while capital corridor expansion must target transport-poor districts D12 (Lashkar) and D21 (Ushkan) rather than metropolitan centers where raw boardings merely reflect population size.**

This dashboard is engineered for three distinct audiences:
1. **The Secretary:** Delivers an immediate 30-second verdict in the top-left KPI and decomposition band, pre-empting false claims of operational improvement.
2. **The Finance Director:** Explains why commercial revenue rose 2.2× faster than journeys (+26.9% vs +12.1%) via mode yield divergence.
3. **The Journalist:** Provides full audit transparency, exposing the 14-day February SCADA outage, September reporting cutoffs, and the Simpson's paradox reversal.

---

### 2. Parameter Declarations & Technical Justifications

| Parameter | Selection / Value | Technical & Analytical Justification |
|---|---|---|
| **Analysis Windows** | Punctuality: 2025 Q2 vs 2026 Q2; Ridership/Farebox: 2025-04 through 2026-08 (17 complete months) | Eliminates partial reporting artifacts in late September 2026 (where Bus and Ferry ceased filing returns). Comparing identical calendar quarters neutralizes seasonal weather and holiday variance. |
| **Units & Distinctions** | Boardings (unlinked vehicle legs) vs Journeys (linked origin-to-destination trips) | Boardings count vehicle entries (`ridership_daily`); journeys count transfer-linked tickets (`fare_revenue`). A network transfer factor of **1.30 boardings per journey** prevents adding legs to trips or plotting them on a shared axis. |
| **Denominator & Metric** | Annual Boardings per 1,000 Resident Population | Raw boarding counts scale almost perfectly with population ($r = +0.945$). Normalizing by resident population isolates true public transit reliance and transport poverty ($r = +0.249$). Denominator is explicitly named in words. |
| **Spatial Projection** | Albers Equal-Area Conic (`geolib.equal_area_xy`) | Prevents northern district land-area distortion. In a thematic choropleth, polygon area acts as an visual channel; equal-area projection ensures ink faithfully represents geography without Mercator inflation. |
| **Classification Scheme** | 5-Class Natural Breaks (`Jenks`, `geolib.breaks`) | Natural breaks maximize variance between classes while minimizing within-class variance, partitioning district rates at `[4,683, 10,001, 14,229, 18,454, 25,546, 30,655]` per 1,000 residents. |
| **Rate Decomposition** | Exact Two-Term Kitagawa Decomposition (`dashlib.rate_decomposition`) | Exactly partitions network punctuality change into within-mode performance ($\Delta = -1.10$ pts) and modal composition shift ($\Delta = +2.82$ pts), proving that operational efficiency declined across all modes. |

---

### 3. The Counterfactual: Siting the Next Transit Corridor

Four districts have formally petitioned the Board for the next major capital transit corridor. If the Board allocates infrastructure capital based on raw boarding counts, the funds would flow to:
1. **D17 (Qilabad):** 177,420,069 boardings (Rank #1)
2. **D09 (Ilyaspur):** 175,909,451 boardings (Rank #2)
3. **D13 (Mehrabad):** 96,977,557 boardings (Rank #3)

**Why the Raw Count Lies:**  
The correlation between raw boardings and resident population is $r = \mathbf{+0.945}$. Siting transit corridors on raw counts simply reconstructs a population census.
- **D17 Qilabad** generates 177.4M boardings solely because it houses 10.97 million people. Its actual per-capita transit reliance is **16,179 boardings per 1,000 residents** — which ranks **12th in the federation**, barely above the national average (15,099).
- **D13 Mehrabad** generates 97.0M boardings across 6.33 million residents, yielding a reliance rate of **15,328 per 1,000 residents** (Rank #15).

When normalized by resident population, genuine transport dependency is revealed:
1. **D12 (Lashkar):** **30,655** boardings / 1,000 residents (Rank #1 in reliance; Rank #9 in raw volume)
2. **D21 (Ushkan):** **28,101** boardings / 1,000 residents (Rank #2 in reliance; Rank #10 in raw volume)
3. **D09 (Ilyaspur):** **25,546** boardings / 1,000 residents (Rank #3 in reliance; Rank #2 in raw volume)

**The Critical Board Finding — District D09 (Ilyaspur):**  
Across all 24 districts, **exactly 1 district appears on both top-3 lists: D09 Ilyaspur**. Ilyaspur is the federation's industrial economic engine (6.89M residents) AND maintains an extraordinary transit intensity of 25.5k boardings/1k residents. It represents the highest concentration of total transit demand and constitutes the primary candidate for heavy-rail capacity expansion.

---

### 4. Ethics and Spatial Equity Clause

Allocating capital corridors by raw counts creates an acute spatial injustice:
- The 5 most populous districts occupy only **12.6% of the federation's land** but house **59.9% of the population**. A raw count map directs 100% of capital into these already dense urban cores.
- In doing so, it **takes infrastructure away from D12 Lashkar and D21 Ushkan** — peripheral agricultural and manufacturing districts where residents make **almost double the transit trips per capita** of metropolitan Qilabad residents, but suffer from sparse, overcrowded bus feeder routes.
- **Policy Directive:** The Board must reject raw count lobbying and award the next corridor capital grant to the **D12–D21 Southern Transit Spine**, connecting the federation's most transit-dependent citizens to regional employment centers.

