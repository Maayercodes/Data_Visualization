"""
build_partA_pdf.py - Compiles the 9-case diagnostic report into partA_diagnosis.pdf.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)

Generates a publication-grade PDF containing:
- Both figures per case (Rebuild and Redesign)
- Invited Conclusion & Decoy Objection ruled out with data
- Named Mechanism with exact mathematical proofs from the data
- Redesign justification based on Lecture 9 & 10 rules
"""

import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(CURRENT_DIR, "outputs&Results")):
    PDF_PATH = os.path.join(CURRENT_DIR, "outputs&Results", "partA_diagnosis.pdf")
    FIG_DIR = os.path.join(CURRENT_DIR, "outputs&Results", "figures_partA")
else:
    PDF_PATH = os.path.join(CURRENT_DIR, "partA_diagnosis.pdf")
    FIG_DIR = os.path.join(CURRENT_DIR, "figures_partA")


class NumberedCanvas(canvas.Canvas):
    """Two-pass canvas for professional page numbering and running headers."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super().showPage()
        super().save()

    def draw_header_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#595959"))
        
        # Header (Pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 11 * 72 - 36, "CDB601220 Data Visualization — Part A: Diagnostic Audit of Nine Multivariate & Geospatial Visualizations")
            self.setStrokeColor(colors.HexColor("#D3D3D3"))
            self.setLineWidth(0.5)
            self.line(54, 11 * 72 - 40, 8.5 * 72 - 54, 11 * 72 - 40)
            
        # Footer
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(8.5 * 72 - 54, 30, page_str)
        self.drawString(54, 30, "ACADEMIC & STATISTICAL AUDIT — CDB601220 WEEK 5")
        self.setStrokeColor(colors.HexColor("#D3D3D3"))
        self.setLineWidth(0.5)
        self.line(54, 40, 8.5 * 72 - 54, 40)
        self.restoreState()


CASES = [
    {
        "num": 1,
        "title": "Case 1 · \"Population and healthcare access are unrelated — the large countries are spread right across the range\"",
        "file": "health_indicators.csv",
        "rebuild_fig": "case01_rebuild.png",
        "redesign_fig": "case01_redesign.png",
        "self_check": "60 marks. Population ratio max/min = 589x. Drawn area ratio = 346,921x; 9 countries < 2.0M are smaller than 4 pt².",
        "conclusion": "Population size has no relationship with national healthcare access rating; large nations are randomly dispersed across the full y-axis range.",
        "decoy": "Decoy Objection: The sample size is too small (n=60) or the logarithmic x-axis invalidates the linear regression. Refutation from data: The dataset contains 60 distinct countries spanning three orders of economic magnitude; logarithmic scaling on GDP per capita is standard econometric practice. The decoy falsely attributes the problem to the x-axis scale rather than the size encoding.",
        "mechanism": "Radius vs. Area Scaling Violation (Double-Squaring Mark Area, Slide 10). In Matplotlib, ax.scatter(s=...) natively expects area in points². By specifying s = pop_m**2, the analyst made the mark radius proportional to population, causing mark area to scale quadratically as pop_m² (an O(r⁴) ink explosion). The true population spans 0.6M to 353.4M (a 589x ratio). When squared into area, the largest mark (Wessant, 353.4M) balloons to 124,891 pt²—drawing 346,921x the area of the smallest (Ironvale, 0.6M at 0.36 pt²). Exactly 9 nations with populations under 2.0M vanish into microscopic specks under 4 pt² (radius < 1 pt), completely concealing small-population outcomes and violating Cleveland & McGill's area-judgment psychophysical laws. Furthermore, no size legend was provided, rendering mark area arbitrary decoration (Slide 11).",
        "redesign_desc": "Honest area scaling strictly proportional to population using calibrated sizes=(35, 750) pt²; mandatory 3-reference circle size legend (1M, 50M, 350M); categorical Okabe-Ito color palette carrying region identity (Slide 40); direct labeling of key reference nations (Aldonia, Wessant, Ironvale, Vornath)."
    },
    {
        "num": 2,
        "title": "Case 2 · \"The outbreak is concentrated in the three districts around the capital\"",
        "file": "district_health.csv + districts.geojson",
        "rebuild_fig": "case02_rebuild.png",
        "redesign_fig": "case02_redesign.png",
        "self_check": "24 districts, 30,564 cases, 57,857,000 population. Top three by count: D17 (3,805), D13 (2,854), D09 (2,736).",
        "conclusion": "Epidemiological risk is acutely concentrated in capital districts D17, D13, and D09, requiring priority allocation of national relief resources.",
        "decoy": "Decoy Objection: Natural breaks (Jenks) was an unsuitable classification scheme and equal-interval bins should have been used. Refutation from data: Jenks provides the mathematical maximum goodness of variance fit (GVF = 0.969); switching to equal-interval or quantile bins maintains D17, D13, and D09 as the highest-intensity class because the underlying variable itself is unnormalized.",
        "mechanism": "Unnormalized Raw-Count Choropleth as a Population Map (Slide 37). Raw case counts are almost perfectly collinear with resident population (Pearson r = +0.986 across the 24 districts). Districts D17, D13, and D09 contain the highest case counts exclusively because they are the three most populous metropolises in the federation (holding 39.4% of total residents). When normalized by resident population into true epidemiological incidence (cases per 100,000 residents), capital districts D17, D13, and D09 drop to 16th, 18th, and 14th rank (53.6, 50.8, and 54.7 per 100k, indistinguishable from the national mean of 52.8). The genuine epidemiological hotspots are peripheral districts D19 (108.9/100k), D20 (104.3/100k), and D21 (101.8/100k)—an overlap of exactly zero with the count map!",
        "redesign_desc": "Equal-area projected choropleth (Lambert Cylindrical) normalized by resident population (cases per 100,000 residents); 5-class Jenks natural breaks with class limits explicitly printed in the legend; legend title declaring the denominator in words ('Cases per 100,000 residents')."
    },
    {
        "num": 3,
        "title": "Case 3 · \"GDP per capita barely varies across the sample\"",
        "file": "health_indicators.csv",
        "rebuild_fig": "case03_rebuild.png",
        "redesign_fig": "case03_redesign.png",
        "self_check": "After min-max scaling, 58 of 60 countries sit below 0.10 on the gdp_pc axis and median lands at 0.0174.",
        "conclusion": "Economic prosperity is virtually homogeneous across the sample, with negligible variation in living standards across almost all surveyed nations.",
        "decoy": "Decoy Objection: Parallel coordinates is an inappropriate chart idiom for macroeconomic variables and a scatter plot should replace it. Refutation from data: Parallel coordinates is mathematically sound for 5-dimensional data; the distortion originates entirely in the normalization transform, not the geometric coordinate system.",
        "mechanism": "Min-Max Axis Compression Induced by Extreme Right-Skew / Outlier (Slide 22). Min-max scaling computes (x - x_min) / (x_max - x_min). The nation of Aldonia has an extreme GDP per capita of $120,219, while the second-highest nation (Brightmoor) is $13,009 and the minimum (Ironvale) is $283. The denominator is inflated 9.2x by a single national outlier, crushing 58 of 60 nations into the bottom decile (< 0.10) and fixing the sample median to 0.017. Across the remaining 59 nations, GDP per capita actually varies 46-fold ($283 to $13,009), representing massive macroeconomic inequality that is completely erased by linear min-max scaling.",
        "redesign_desc": "Percentile Rank scaling (geolib.scale_frame(how='rank')) or logarithmic normalization; maps the 60 countries uniformly across [0, 1] regardless of skew; true minimum ($283) and maximum ($120,219) dollar values printed at axis terminals; declared scaling rule on figure."
    },
    {
        "num": 4,
        "title": "Case 4 · \"Healthcare access and case rate are unrelated — there is no crossing pattern between them\"",
        "file": "health_indicators.csv",
        "rebuild_fig": "case04_rebuild.png",
        "redesign_fig": "case04_redesign.png",
        "self_check": "Five axes in file order; healthcare_access and cases_per_100k are 3 axes apart (urban_pct and median_age between them).",
        "conclusion": "National healthcare access rating provides zero protective association against disease transmission or case incidence.",
        "decoy": "Decoy Objection: Parallel coordinates plots cannot detect inverse correlations, only positive alignments. Refutation from data: Parallel coordinates natively displays inverse relationships as an X-shaped crossing waist, but solely between strictly adjacent axes (Slide 23 & Inselberg 1985).",
        "mechanism": "Arbitrary Axis Ordering Masking Pairwise Correlations (Slide 24). A parallel coordinates plot only connects polyline segments between adjacent vertical axes. In the raw file order (gdp_pc, healthcare_access, urban_pct, median_age, cases_per_100k), healthcare_access (axis 2) and cases_per_100k (axis 5) are separated by two intermediate variables. Their line segments never directly meet. In reality, healthcare_access and cases_per_100k have a Pearson correlation of r = -0.799—the single strongest relationship in the entire dataset!",
        "redesign_desc": "Greedy correlation chain ordering (geolib.corr_chain): healthcare_access -> cases_per_100k -> urban_pct -> median_age -> gdp_pc. Placing healthcare access adjacent to case rate immediately reveals the dramatic, tight X-shaped crossing waist; brushed highlighting on low-access nations."
    },
    {
        "num": 5,
        "title": "Case 5 · \"There is a clear five-level gradient in incidence across the federation\"",
        "file": "case05_flat_rates.csv + districts.geojson",
        "rebuild_fig": "case05_rebuild.png",
        "redesign_fig": "case05_redesign.png",
        "self_check": "24 districts. Rate spans 31.07 to 33.40 per 100,000 — total spread of 7.21% of the mean.",
        "conclusion": "The federation suffers from a stark, 5-tier geographic divide in disease incidence, with severe regional clusters in the darkest units.",
        "decoy": "Decoy Objection: The colormap ramp is poorly calibrated or lacks sufficient luminance contrast. Refutation from data: The sequential ramp uses standard perceptual steps; changing the color ramp does not alter the fact that quantile classification forcibly forces equal partition counts into every bin.",
        "mechanism": "Quantile Classification Forcing Artificial Gradients onto Near-Uniform Data (Slide 39). Quantile classification divides ranked units into equal 20% bins (~4.8 districts each) regardless of the variance of the underlying variable. The incidence across all 24 districts is virtually identical: the minimum is 31.07 and the maximum is 33.40 per 100,000—a total range of just 2.33 per 100k (7.2% of the mean). This microscopic stochastic noise is artificially amplified across the full spectrum from pale tint to saturated dark navy, inventing an epidemiological crisis out of flat noise.",
        "redesign_desc": "Equal-interval classification anchored on a meaningful epidemiological baseline [0, 40] per 100k, placing all 24 districts into a single uniform shade; accompanied by an inset distribution histogram displaying the narrow 31.1–33.4 cluster and mean reference line."
    },
    {
        "num": 6,
        "title": "Case 6 · \"Unit U32 is a hotspot — it is running at nearly five times the national rate\"",
        "file": "smallarea_cases.csv",
        "rebuild_fig": "case06_rebuild.png",
        "redesign_fig": "case06_redesign.png",
        "self_check": "40 units. Pooled rate 8.72/100k. U32 reads 40.91 (4.7x mean, 9 cases in 22,000). 10 units with pop > 100k fall in 5.5–12.0.",
        "conclusion": "Unit U32 is a catastrophic epidemiological hotspot requiring urgent emergency lockdown and medical intervention.",
        "decoy": "Decoy Objection: Unit U32 contains an arithmetic data-entry error or clerical typo in case recording. Refutation from data: The arithmetic is exact: 9 cases / 22,000 population * 100,000 = 40.91 per 100k. The error is statistical interpretation, not arithmetic calculation.",
        "mechanism": "Small-Area Rate Instability / Law of Small Numbers (Slide 45). In small populations, binomial and Poisson sampling variance explodes. In a small unit of 22,000 people, every single case swings the calculated rate by 4.55 per 100k. In truth, all 40 units were drawn from an identical underlying true rate of 8.72 per 100k! The 95% Poisson confidence envelope for n=22,000 extends from 0.0 to 21.06 per 100k. In a sample of 40 trials, finding 1 unit exceeding 95% limits (1/40 = 2.5%) is completely expected by pure chance under alpha=0.05. Meanwhile, all 10 units with population > 100,000 tightly converge between 5.5 and 12.0.",
        "redesign_desc": "Poisson Funnel Plot (geolib.funnel_limits) plotting observed rate against population with 95% and 99.8% Poisson control limits and national pooled benchmark (8.72/100k); proves U32 is expected stochastic sampling noise rather than an operational hotspot."
    },
    {
        "num": 7,
        "title": "Case 7 · \"District income and case rate are only weakly related — r is about −0.31\"",
        "file": "district_health.csv + districts_coarse.geojson",
        "rebuild_fig": "case07_rebuild.png",
        "redesign_fig": "case07_redesign.png",
        "self_check": "District correlation r = -0.308 across 24 districts. Aggregated 6 coarse zones correlation r = -0.746.",
        "conclusion": "District income per capita has only a weak, negligible buffering association with disease incidence across the country.",
        "decoy": "Decoy Objection: The relationship is strongly non-linear (e.g., logarithmic) and Pearson's r is inadequate. Refutation from data: Logarithmic transformation of income yields r = -0.32, which is virtually identical. The failure originates in spatial aggregation and boundary definition.",
        "mechanism": "Modifiable Areal Unit Problem (MAUP) Scale & Zoning Effects (Slide 44 & Openshaw 1984). Aggregating spatial data into arbitrary administrative partitions alters statistical correlation. At the 24-district level, unweighted correlation is r = -0.308. When districts are aggregated into the six administrative zones defined in districts_coarse.geojson, the correlation jumps to r = -0.746! Furthermore, within individual zones (zoning effect), correlation fluctuates wildly from r = -0.687 (Zone P3) to r = +0.775 (Zone P6)—a severe ecological fallacy.",
        "redesign_desc": "Two-panel comparative figure: Panel A displays the 24 districts categorized and colored by zone (within-zone r from -0.69 to +0.78); Panel B displays the aggregated 6 coarse zones, demonstrating the MAUP scale inflation from r = -0.31 to r = -0.75."
    },
    {
        "num": 8,
        "title": "Case 8 · \"This is a rural outbreak — look how much of the map is dark\"",
        "file": "district_health.csv + districts.geojson",
        "rebuild_fig": "case08_rebuild.png",
        "redesign_fig": "case08_redesign.png",
        "self_check": "The five most populous districts account for 12.59% of land area and 59.88% of total population.",
        "conclusion": "The outbreak is predominantly a rural crisis, as dark high-incidence shades cover the vast majority of the national land surface.",
        "decoy": "Decoy Objection: The map should use proportional symbol circles instead of a choropleth. Refutation from data: While proportional symbols solve overlap, the primary visual defect is judging epidemiological burden by physical square kilometers of territory rather than human beings.",
        "mechanism": "Choropleth Land-Area Fallacy / Territory Confounded with Population (Slide 46). In a standard choropleth, sparsely populated rural districts occupy 87.41% of the physical ink and map area, while dense urban districts holding 59.88% of the human population are compressed into just 12.59% of the map surface. Human visual perception naturally weights large physical polygons over tiny urban dots. The impression that 'the country is overrun' is an optical illusion of rural square kilometers.",
        "redesign_desc": "Two-panel redesign (Slide 47 row 3): Left panel presents equal-area choropleth for spatial context; Right panel provides a sorted horizontal bar chart ranking districts by rate, with baseline at zero, district names, and resident population explicitly annotated."
    },
    {
        "num": 9,
        "title": "Case 9 · \"Region A is the stronger of the two — its profile encloses visibly more area\"",
        "file": "region_profiles.csv",
        "rebuild_fig": "case09_rebuild.png",
        "redesign_fig": "case09_redesign.png",
        "self_check": "Two means are 62.3 and 62.0 (diff = 0.33 on 0–100 scale). File order enclosed areas: Region A = 9,933, Region B = 9,433.",
        "conclusion": "Region A demonstrates decisively superior overall service performance because its radar profile encloses visibly greater surface area.",
        "decoy": "Decoy Objection: The radar chart lacked sufficient transparency or axis markers were uncalibrated. Refutation from data: The radar chart has explicit 0–100 radial gridlines and 30% alpha fill; the distortion is mathematical to the radar polygon geometry itself.",
        "mechanism": "Radar Chart Area Distortion and Arbitrary Axis Sequence Bias (Slide 26). The enclosed polygon area of a k-sided radar chart is Area = 0.5 * sin(2π/k) * sum(x_i * x_{i+1}). The visual mark area scales quadratically (O(x²)) and is entirely dependent on which indicators happen to be placed adjacent to one another. Permuting the arbitrary sequence of axes changes the enclosed area completely while underlying numbers remain identical. In reality, the two regions have virtually identical mean scores: 62.33 vs 62.00—a negligible difference of 0.33 points (0.5%)!",
        "redesign_desc": "Aligned horizontal dumbbell plot on a shared common scale [0, 100]; uses Position on a Common Scale (Cleveland & McGill Rank 1 channel); eliminates spurious polygon area multiplication; explicitly displays exact values and regional means."
    }
]


def build_pdf():
    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=letter,
        leftMargin=40,
        rightMargin=40,
        topMargin=46,
        bottomMargin=46
    )

    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#0072B2"),
        spaceAfter=4
    )
    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#595959"),
        spaceAfter=14
    )
    case_header_style = ParagraphStyle(
        "CaseHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11.5,
        leading=14.5,
        textColor=colors.HexColor("#D55E00"),
        spaceBefore=8,
        spaceAfter=5
    )
    sec_label_style = ParagraphStyle(
        "SecLabel",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#0072B2")
    )
    body_style = ParagraphStyle(
        "BodyDark",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#222222")
    )

    story = []

    # Title Banner
    story.append(Paragraph("Part A · Diagnostic Audit & Redesign of Nine Misleading Charts", title_style))
    story.append(Paragraph("<b>Course:</b> CDB601220 Data Visualization (Week 5) &nbsp;|&nbsp; <b>Total Marks:</b> 36 &nbsp;|&nbsp; <b>CLO Coverage:</b> CLO2 (Competence)<br/>"
                           "<i>Every chart below was arithmetically correct, yet fundamentally misleading due to encoding channel or geospatial boundary failures. For each case, this audit reports the published claim, hits the self-check number, refutes the decoy objection with empirical proof, names the root mechanism, and presents an honest redesign.</i>", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#0072B2"), spaceAfter=10))

    for c in CASES:
        case_flow = []
        
        # Header
        case_flow.append(Paragraph(f"<b>{c['title']}</b>", case_header_style))
        case_flow.append(Paragraph(f"<b>Source Dataset:</b> <code>{c['file']}</code> &nbsp;|&nbsp; <b>Self-Check Result:</b> {c['self_check']}", subtitle_style))
        
        # Side-by-side figures
        rebuild_path = os.path.join(FIG_DIR, c["rebuild_fig"])
        redesign_path = os.path.join(FIG_DIR, c["redesign_fig"])
        
        img_rebuild = Image(rebuild_path, width=3.4 * 72, height=1.75 * 72)
        img_redesign = Image(redesign_path, width=3.9 * 72, height=1.75 * 72)
        
        fig_table = Table([[img_rebuild, img_redesign]], colWidths=[3.6 * 72, 4.0 * 72])
        fig_table.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
        ]))
        case_flow.append(fig_table)
        case_flow.append(Spacer(1, 4))
        
        # Diagnostic Table
        diag_data = [
            [Paragraph("<b>1. Invited Conclusion:</b>", sec_label_style), Paragraph(c["conclusion"], body_style)],
            [Paragraph("<b>2. Decoy Objection & Refutation:</b>", sec_label_style), Paragraph(c["decoy"], body_style)],
            [Paragraph("<b>3. Named Mechanism & Proof:</b>", sec_label_style), Paragraph(c["mechanism"], body_style)],
            [Paragraph("<b>4. Honest Redesign Rationale:</b>", sec_label_style), Paragraph(c["redesign_desc"], body_style)],
        ]
        
        diag_table = Table(diag_data, colWidths=[1.7 * 72, 5.9 * 72])
        diag_table.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F9F9FB")),
            ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D3D3D3")),
            ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E5E5E5")),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ]))
        case_flow.append(diag_table)
        case_flow.append(Spacer(1, 12))
        
        story.append(KeepTogether(case_flow))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"[PDF Compilation Complete]: {PDF_PATH} ({len(CASES)} cases audited)")


if __name__ == "__main__":
    build_pdf()

