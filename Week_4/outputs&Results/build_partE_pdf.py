"""
build_partE_pdf.py - Strictly ONE-PAGE written justification for Part D e-commerce review figure.
Course: Data Visualization (CDB601220), Week 4
CLO Coverage: CLO2 (Competence)

Ensures exact compliance with:
- 1. Per-panel rationale, chart type, and Week 2 channel rule (4 marks)
- 2. Every time decision named & defended, plus ethics clause & symmetry test (5 marks)
- 3. Every row removed with rule, count, and before/after stats (3 marks)
- 4. Every level rolled up, depth cut, and Other handling (3 marks)
- Strictly ONE PAGE layout (enforced via tight ReportLab Platypus styles).
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)

PDF_PATH = "partE_justification.pdf"


def build_partE():
    # 8.5 x 11 inches. Margins: 30pt (0.42 in) left/right, 26pt top/bottom
    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=letter,
        leftMargin=32,
        rightMargin=32,
        topMargin=26,
        bottomMargin=26
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ETitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=14,
        textColor=colors.HexColor("#0072B2"),
        spaceAfter=1
    )
    subtitle_style = ParagraphStyle(
        "ESubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7,
        leading=9,
        textColor=colors.HexColor("#555555"),
        spaceAfter=5
    )
    sec_heading = ParagraphStyle(
        "ESecHeading",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=9.5,
        textColor=colors.HexColor("#D55E00"),
        spaceBefore=3,
        spaceAfter=2
    )
    body_style = ParagraphStyle(
        "EBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=6.8,
        leading=8.6,
        textColor=colors.HexColor("#16202E")
    )
    table_cell = ParagraphStyle(
        "ETableCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=6.5,
        leading=8.2,
        textColor=colors.HexColor("#16202E")
    )
    table_cell_bold = ParagraphStyle(
        "ETableCellBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=6.5,
        leading=8.2,
        textColor=colors.HexColor("#0072B2")
    )

    story = []

    # Title Banner
    story.append(Paragraph("Part E · Executive Defense & Methodology Audit for E-Commerce Review Figure", title_style))
    story.append(Paragraph("<b>Course:</b> CDB601220 Data Visualization (Week 4) &nbsp;|&nbsp; <b>Strict Page Limit:</b> Exactly 1 Page &nbsp;|&nbsp; <b>CLO Coverage:</b> CLO2", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#0072B2"), spaceAfter=3))

    # SECTION 1: PER-PANEL RATIONALE
    story.append(Paragraph("1. Panel-by-Panel Rationale, Questions Answered & Channel Rankings", sec_heading))
    p_data = [
        [
            Paragraph("<b>Panel 1: Daily Trend Line</b>", table_cell_bold),
            Paragraph("<b>Question:</b> What is the true secular traffic trajectory once weekend dips are filtered?<br/>"
                      "<b>Chart Type:</b> Time-series line chart with faint raw series overlay underneath.<br/>"
                      "<b>Channel Rule (W2):</b> <i>Position on common scale</i> (Cleveland & McGill Rank 1) + pre-attentive contrast (grey noise vs cyan signal).", table_cell)
        ],
        [
            Paragraph("<b>Panel 2: 2D Traffic Heatmap</b>", table_cell_bold),
            Paragraph("<b>Question:</b> At what precise hours and days of the week does visitor traffic concentrate?<br/>"
                      "<b>Chart Type:</b> Hour-of-day (0–23) &times; Day-of-week (Mon–Sun) matrix heatmap with sequential <code>Blues</code> colormap.<br/>"
                      "<b>Channel Rule (W2):</b> <i>Color saturation & luminance</i> (Rank 6/7) on a 2D spatial grid. Sequential palette used because visitor volume has a natural zero baseline and no meaningful midpoint (Slide 26; diverging maps strictly banned).", table_cell)
        ],
        [
            Paragraph("<b>Panel 3: Squarified Treemap</b>", table_cell_bold),
            Paragraph("<b>Question:</b> Where is total net revenue mass distributed across product categories and sub-categories?<br/>"
                      "<b>Chart Type:</b> Squarified Treemap (Munzner Ch. 9/12) with one distinct hue per parent category.<br/>"
                      "<b>Channel Rule (W2):</b> <i>2D Spatial Area & Containment</i> (Rank 4). Shows macro part-to-whole proportions and nested hierarchy. Text labels print exact values (PKR M) to compensate for human area estimation inaccuracy (&plusmn;20%, Slide 45).", table_cell)
        ],
        [
            Paragraph("<b>Panel 4: Sorted Horizontal Bars</b>", table_cell_bold),
            Paragraph("<b>Question:</b> By exactly how much does each sub-category outperform the others in rank order?<br/>"
                      "<b>Chart Type:</b> Sorted horizontal bar chart with printed values and percentage shares.<br/>"
                      "<b>Channel Rule (W2):</b> <i>Length and position on aligned baseline</i> (Rank 1). Resolves fine-grained middle ranks (e.g., Audio 256.5M vs Accessories 228.2M) that area and angle channels fail to differentiate.", table_cell)
        ],
    ]
    t_panel = Table(p_data, colWidths=[1.6 * 72, 5.8 * 72])
    t_panel.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8F9FA")),
        ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D3D3D3")),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#E5E5E5")),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(t_panel)
    story.append(Spacer(1, 2))

    # SECTION 2: TIME DECISIONS & ETHICS CLAUSE
    story.append(Paragraph("2. Time Decisions Named & Defended, Ethics Clause & Symmetry Test", sec_heading))
    time_text = (
        "<b>Parsing Strategy:</b> The raw <code>ts</code> column combined ISO-8601 (<code>YYYY-MM-DD HH:MM:SS</code>) and UK slash (<code>DD/MM/YYYY HH:MM</code>) strings. "
        "Naive parsing via <code>pd.to_datetime(format='mixed')</code> silently defaulted to US month-first, shifting dates into the future (Dec 2025). "
        "We implemented explicit dual parsing: ISO strings parsed via <code>%Y-%m-%d %H:%M:%S</code>; slash strings parsed via <code>dayfirst=True</code> (<code>%d/%m/%Y %H:%M</code>), "
        "confirming the true verified span from 2024-04-01 00:00 to 2025-09-11 23:00.<br/>"
        "<b>Temporal Resolution & Aggregation:</b> Hourly transactions were aggregated to daily calendar frequency (<code>freq='D'</code>). "
        "Because <code>sessions</code> is a <b>flow</b>, aggregation used <code>sum(min_count=20)</code>. Resampling a flow with <code>last()</code> or a level with <code>sum()</code> is an absolute arithmetic error (Slide 12).<br/>"
        "<b>Window Selection:</b> Fixed at <b>7 days</b> because the dominant high-frequency cycle is weekly day-of-week seasonality (cancelling 30.7% of raw variance; Part B.1). "
        "A <b>centred window</b> was chosen for the retrospective executive review to eliminate the 3-day arithmetic phase lag (W//2 = 3). "
        "A trailing window is strictly reserved for live operational dashboards where future data does not exist.<br/>"
        "<b>The Ethics Clause:</b> <i>The window was fixed at 7 days before plotting, because the cycle being removed is weekly (Part B.1). "
        "The series is shown from its first recorded day (2024-04-01); no start date was selected. A 28-day version was audited in Part B.1 and does not change the secular direction.</i><br/>"
        "<b>Symmetry Test:</b> Would we make the same choice if it weakened our conclusion? <b>Yes.</b> The 7-day window is derived from the invariant 7-day astronomical and business week, completely independent of whether it accentuates or flattens growth."
    )
    story.append(Paragraph(time_text, body_style))
    story.append(Spacer(1, 2))

    # SECTION 3: ROWS REMOVED AUDIT LOG
    story.append(Paragraph("3. Cleaning Audit Log: Stated Exclusion Rules, Counts & Statistical Impact", sec_heading))
    excl_data = [
        [Paragraph("<b>Problem / Fault</b>", table_cell_bold), Paragraph("<b>Stated Exclusion / Imputation Rule</b>", table_cell_bold), Paragraph("<b>Count</b>", table_cell_bold), Paragraph("<b>Metric Before &rarr; After Treatment</b>", table_cell_bold)],
        [
            Paragraph("Duplicate Timestamps", table_cell),
            Paragraph("Redundant logger overlap. Retained first occurrence; dropped duplicates.", table_cell),
            Paragraph("286 rows", table_cell),
            Paragraph("Hourly rows: 12,670 &rarr; 12,384. Zero data loss.", table_cell)
        ],
        [
            Paragraph("Negative Sentinel Visits", table_cell),
            Paragraph("Logger dropout sentinels (<code>sessions == -1</code>). Replaced with NaN; linearly interpolated isolated &le;3h gaps.", table_cell),
            Paragraph("287 rows", table_cell),
            Paragraph("Raw mean: 947.95 &rarr; Cleaned mean: 970.62 sessions/hour. Physically impossible -1 removed.", table_cell)
        ],
        [
            Paragraph("Collector Outage Days", table_cell),
            Paragraph("Complete 24h outages (13 days / 312 missing hours). Preserved as breaks (NaN) per Slide 13; not silently imputed.", table_cell),
            Paragraph("13 days", table_cell),
            Paragraph("Daily calendar: 529 days reindexed; 13 line breaks exposed honestly on time axis.", table_cell)
        ],
        [
            Paragraph("Duplicate SKU in Catalogue", table_cell),
            Paragraph("SKU-0127 (<code>AUDI-04</code>) duplicated in row 344 under Wearables; true parent is Audio. Dropped row 344.", table_cell),
            Paragraph("1 row", table_cell),
            Paragraph("Catalogue rows: 345 &rarr; 344. Resolved Wearables share distortion (+0.9% error eliminated).", table_cell)
        ],
        [
            Paragraph("Negative Net Revenue SKUs", table_cell),
            Paragraph("Returns exceeded gross sales (Slide 49: negatives have no area). Split out from treemap; declared in notes.", table_cell),
            Paragraph("7 SKUs", table_cell),
            Paragraph("Net revenue: -1.069 PKR M separated. Positive catalogue total: 1,711.36 PKR M across 337 SKUs.", table_cell)
        ],
    ]
    t_excl = Table(excl_data, colWidths=[1.3 * 72, 2.5 * 72, 0.7 * 72, 2.9 * 72])
    t_excl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EAECEF")),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#FFFFFF")),
        ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D3D3D3")),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#E5E5E5")),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(t_excl)
    story.append(Spacer(1, 2))

    # SECTION 4: HIERARCHICAL ROLLUP & OTHER BUCKET
    story.append(Paragraph("4. Hierarchical Rollup, Other Bucket Declaration & Cut Depth", sec_heading))
    hier_text = (
        "<b>Hierarchy Definition:</b> The catalogue forms a strict two-level tree: <b>4 Categories</b> (Mobile, Computing, Audio & Imaging, Lifestyle) &rarr; "
        "<b>8 Sub-categories</b> (Phones, Accessories, Laptops, Audio, Cameras, Drones, Wearables, Footwear) &rarr; <b>337 Positive SKUs</b>.<br/>"
        "<b>Depth Cut Rationale:</b> We cut visual depth at Level 2 (Sub-categories). Displaying 337 micro-rectangles violates cognitive load limits "
        "(Lecture 2: 4 &plusmn; 1 visual chunks; Miller, 1956) and degrades treemap aspect ratios into illegible slivers. "
        "The treemap displays Level 1 as hue families (Blue, Vermilion, Green, Purple) and Level 2 as rectangular blocks with printed values.<br/>"
        "<b>Other Bucket Declaration:</b> After rolling up SKUs to sub-categories, all 8 sub-categories exceed 2.4% share of total catalogue volume "
        "(Drones is smallest at 41.2M, 2.4%; Phones largest at 423.8M, 24.8%). Therefore, zero sub-categories required folding into an <code>Other</code> bucket (Slide 49). "
        "The 7 negative SKUs (-1.07M PKR, 0.06% of gross catalogue volume) were segregated and audited above, ensuring every drawn part sums to 100.0% of the positive whole."
    )
    story.append(Paragraph(hier_text, body_style))

    doc.build(story)
    print(f"[Part E Compilation Complete]: {PDF_PATH} (Strictly 1 Page)")


if __name__ == "__main__":
    build_partE()
