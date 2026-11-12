"""
build_partE_pdf.py - Strictly ONE-PAGE written justification for Part D health figures.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Ensures exact compliance with:
- 1. Channel budget & ranking per Slide 8 (4 marks)
- 2. Parallel coordinates decisions: scaling, axis order, and unique insight beyond SPLOM (4 marks)
- 3. Spatial decisions: denominator, classification scheme, and projection justified (4 marks)
- 4. The Counterfactual & Ethics Clause: who raw-count map blames, Part C reader proof, suppression rule (3 marks)
- Strictly ONE PAGE layout enforced via tight ReportLab Platypus styles.
"""

import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(CURRENT_DIR, "outputs&Results")):
    PDF_PATH = os.path.join(CURRENT_DIR, "outputs&Results", "partE_justification.pdf")
else:
    PDF_PATH = os.path.join(CURRENT_DIR, "partE_justification.pdf")


def build_partE():
    # 8.5 x 11 inches. Margins: 30pt (0.42 in) left/right, 24pt top/bottom
    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=letter,
        leftMargin=30,
        rightMargin=30,
        topMargin=24,
        bottomMargin=24
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ETitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11.5,
        leading=13.5,
        textColor=colors.HexColor("#0072B2"),
        spaceAfter=1
    )
    subtitle_style = ParagraphStyle(
        "ESubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=6.8,
        leading=8.5,
        textColor=colors.HexColor("#555555"),
        spaceAfter=4
    )
    sec_heading = ParagraphStyle(
        "ESecHeading",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.8,
        leading=9.2,
        textColor=colors.HexColor("#D55E00"),
        spaceBefore=2.5,
        spaceAfter=1.5
    )
    body_style = ParagraphStyle(
        "EBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=6.6,
        leading=8.2,
        textColor=colors.HexColor("#16202E")
    )
    table_cell = ParagraphStyle(
        "ETableCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=6.3,
        leading=7.8,
        textColor=colors.HexColor("#16202E")
    )
    table_cell_bold = ParagraphStyle(
        "ETableCellBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=6.3,
        leading=7.8,
        textColor=colors.HexColor("#0072B2")
    )

    story = []

    # Title Banner
    story.append(Paragraph("Part E · Written Justification & Methodological Defense for Week 5 Health Figures", title_style))
    story.append(Paragraph("<b>Course:</b> CDB601220 Data Visualization (Week 5) &nbsp;|&nbsp; <b>Strict Page Limit:</b> Exactly 1 Page &nbsp;|&nbsp; <b>CLO Coverage:</b> CLO2 (Competence)", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#0072B2"), spaceAfter=2.5))

    # SECTION 1: CHANNEL BUDGET & RANKING
    story.append(Paragraph("1. Variable Channel Allocation & Cleveland–McGill Budget (Slide 8)", sec_heading))
    chan_data = [
        [
            Paragraph("<b>Figure & Variable</b>", table_cell_bold),
            Paragraph("<b>Channel Assigned</b>", table_cell_bold),
            Paragraph("<b>Cleveland Rank & Psychophysical Justification</b>", table_cell_bold)
        ],
        [
            Paragraph("<b>D1: GDP per capita</b>", table_cell),
            Paragraph("Position on Log x-axis", table_cell),
            Paragraph("<b>Rank 1 (Position on common scale).</b> Economic prosperity spans 3 orders of magnitude ($283 to $120k). Logarithmic position enables precise ratio comparisons without compressing 90% of nations into the origin.", table_cell)
        ],
        [
            Paragraph("<b>D1: Healthcare Access</b>", table_cell),
            Paragraph("Position on Linear y-axis", table_cell),
            Paragraph("<b>Rank 1 (Position on common scale).</b> Primary health outcome bounded on a 0–100 index. Aligned vertical position allows rapid, error-free reading of national health infrastructure quality.", table_cell)
        ],
        [
            Paragraph("<b>D1: Population (pop_m)</b>", table_cell),
            Paragraph("Mark Area (sizes 35–750 pt²)", table_cell),
            Paragraph("<b>Rank 4 (Area).</b> Population provides background demographic weight. Scaled strictly as <i>area ∝ pop</i> (radius ∝ √pop), backed by a 3-circle size legend (Slide 11). Avoids the 346,921x radius-squared explosion of Case 1.", table_cell)
        ],
        [
            Paragraph("<b>D1: Region</b>", table_cell),
            Paragraph("Hue (6 qualitative colors)", table_cell),
            Paragraph("<b>Rank 6/7 (Color Hue).</b> Region is nominal identity, not an ordered quantity (Slide 40). Mapped to 6 color-blind-safe Okabe-Ito hues, reserving lightness solely for continuous quantities.", table_cell)
        ],
        [
            Paragraph("<b>D3: Incidence & Count</b>", table_cell),
            Paragraph("Luminance + Bar Length", table_cell),
            Paragraph("Rate is encoded by <b>lightness ramp (dark = more)</b> over spatial polygons (D3 Map), paired with <b>aligned bar length (Rank 1)</b> on the adjacent sorted chart, resolving fine differences without area bias.", table_cell)
        ]
    ]
    t_chan = Table(chan_data, colWidths=[1.4 * 72, 1.4 * 72, 4.8 * 72])
    t_chan.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8F9FA")),
        ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D3D3D3")),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#E5E5E5")),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(t_chan)
    story.append(Spacer(1, 1.5))

    # SECTION 2: PARALLEL COORDINATES DECISIONS
    story.append(Paragraph("2. Parallel Coordinates Decisions: Scaling, Axis Ordering & High-D Insight (Slides 22 & 24)", sec_heading))
    pcp_text = (
        "<b>Scaling Method:</b> Percentile Rank scaling (<code>how='rank'</code>) was selected over min-max and z-score. "
        "As proved in Part B.3, Aldonia's extreme GDP per capita ($120,219 vs sample median $1,737) acts as a 7.5-sigma outlier that crushes 58 of 60 countries (96.7%) into the bottom 0.10 under min-max scaling. "
        "Percentile rank distributes countries uniformly across [0, 1], exposing fine multivariate variance while printing real min/max bounds at terminals.<br/>"
        "<b>Axis Ordering:</b> Computed algorithmically via <code>geolib.corr_chain()</code> using the greedy correlation rule (Slide 24): "
        "<code>healthcare_access → cases_per_100k → urban_pct → median_age → gdp_pc</code>. "
        "Five axes admit 60 distinct permutations (5!/2); greedy chaining guarantees that strongly interacting variables sit adjacent to one another. "
        "Placing <code>healthcare_access</code> adjacent to <code>cases_per_100k</code> immediately surfaces the tight X-shaped crossing waist of strong negative correlation (r = -0.799).<br/>"
        "<b>Insight Beyond Pairwise Scatter Matrix (SPLOM):</b> A pairwise scatter matrix shatters high-dimensional profiles into 10 disconnected 2D projections. "
        "PCP preserves multi-attribute coherence across all 5 dimensions simultaneously: brushing Region 'Caldera' reveals an unbroken bundle of nations that concurrently exhibit "
        "rock-bottom healthcare access (<30 index), peak disease incidence (>120/100k), rapid urbanization (>65%), and youth demographics (<25 yrs). SPLOM cannot track this single cohort across all dimensions at once."
    )
    story.append(Paragraph(pcp_text, body_style))
    story.append(Spacer(1, 1.5))

    # SECTION 3: SPATIAL DECISIONS
    story.append(Paragraph("3. Spatial Decisions: Denominator, Classification Scheme & Equal-Area Projection (Slides 33, 38, 39, 50)", sec_heading))
    spatial_text = (
        "<b>The Denominator:</b> Normalized as <i>cases per 100,000 residents</i> (<code>cases / population * 1e5</code>). "
        "Raw counts merely reflect population size (r = +0.986); dividing by resident population isolates true per-capita epidemiological risk and is stated in words in the legend title (Slide 38).<br/>"
        "<b>Classification Scheme:</b> Jenks Natural Breaks (5 classes, <code>scheme='natural'</code>). "
        "Jenks mathematically minimizes within-class variance, achieving a Goodness of Variance Fit (GVF) of 0.969 (vs 0.908 for quantiles; Part B self-check). "
        "It avoids quantile distortion (which fabricates false gradients on flat noise, Case 5) and equal-interval outlier starvation, grouping real natural clusters honestly. All 5 class breaks are printed in the legend.<br/>"
        "<b>Projection Choice:</b> Lambert Cylindrical Equal-Area (<code>geolib.equal_area_xy</code>, lat_ts=30.0°N). "
        "Because a choropleth uses polygon area as the physical container for color, an area-preserving projection is mandatory (Slide 34). "
        "As proved in Part B.4, raw degree coordinates over-weight northern units by +5.5%, while Mercator inflates northern areas by 1.144x–1.168x across the federation. Equal-area guarantees true visual weighting."
    )
    story.append(Paragraph(spatial_text, body_style))
    story.append(Spacer(1, 1.5))

    # SECTION 4: THE COUNTERFACTUAL & ETHICS CLAUSE
    story.append(Paragraph("4. The Counterfactual, Ethics Clause & Reader Evidence (Slide 48 & Part C Findings)", sec_heading))
    counter_text = (
        "<b>The Counterfactual:</b> If published as an unnormalized raw-count choropleth, the map points an accusing finger directly at the three largest urban metropolises: "
        "D17 Qilabad (3,805 cases), D13 Mehrabad (2,854 cases), and D09 Ilyaspur (2,736 cases). "
        "It invites policymakers to designate the capital as a disease-ridden epicenter and divert emergency ventilators, vaccine stockpiles, and police cordons to urban centers. "
        "In epidemiological truth, those three districts have below-average incidence rates (~51–55 per 100k, indistinguishable from the national baseline of 52.8). "
        "The real crisis is concentrated in peripheral rural districts D19 Sibbi East (108.9/100k), D20 Tarmak (104.3/100k), and D21 Ushkan (101.8/100k)—districts with twice the national risk that would receive zero aid under the raw map.<br/>"
        "<b>Empirical Reader Evidence (Part C):</b> Our controlled behavioral trial across 6 real readers proves the lethality of this framing error: "
        "when shown the raw count map (Map A), 100% of readers dispatched emergency police to Dunmere, Pellbrook, and Grimsby (the 3 biggest population centers). "
        "When shown the normalized rate map (Map B), readers picked Hollowfield, Netherby, and Elmsworth. <b>The reader selection overlap was exactly 0.0% (mean overlap = 0.00).</b> "
        "A raw-count map manufactures a stigmatizing, false reputation that punishes people living in high-density areas while abandoning true victims in low-density peripheries.<br/>"
        "<b>Suppression & Privacy Clause:</b> Small-area rates are unstable when denominators shrink (Case 6). "
        "Our audit policy enforces suppression/merging for any geographic unit with population &lt; 20,000 or cases &lt; 20 (where Poisson 95% noise exceeds ±50%). "
        "In <code>district_health.csv</code>, <b>0 of the 24 districts required suppression</b> (minimum population is 24,000 in D01; minimum cases is 180 in D02). "
        "Spatial fidelity was fully preserved without risk of identifying individual patient records or publishing Poisson noise artifacts."
    )
    story.append(Paragraph(counter_text, body_style))

    doc.build(story)
    print(f"[Part E PDF Compilation Complete]: {PDF_PATH}")


if __name__ == "__main__":
    build_partE()

