"""
build_partA_pdf.py - Compiles the 9-case diagnostic report into partA_diagnosis.pdf.
Course: Data Visualization (CDB601220), Week 4
CLO Coverage: CLO2 (Competence)

Generates a publication-grade PDF containing:
- Both figures per case (Rebuild and Redesign)
- Invited Conclusion & Decoy Objection ruled out with data
- Named Statistical Mechanism with exact mathematical proofs
- Redesign justification based on Lecture 7 & Lecture 8 rules
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

PDF_PATH = "partA_diagnosis.pdf"
FIG_DIR = os.path.join("outputs&Results", "figures_partA")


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
            self.drawString(54, 11 * 72 - 36, "CDB601220 Data Visualization — Part A: Diagnostic Audit of Nine Time-Series & Share Visualizations")
            self.setStrokeColor(colors.HexColor("#D3D3D3"))
            self.setLineWidth(0.5)
            self.line(54, 11 * 72 - 40, 8.5 * 72 - 54, 11 * 72 - 40)
            
        # Footer
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(8.5 * 72 - 54, 30, page_str)
        self.drawString(54, 30, "CONFIDENTIAL & ACADEMIC AUDIT — CDB601220 WEEK 4")
        self.setStrokeColor(colors.HexColor("#D3D3D3"))
        self.setLineWidth(0.5)
        self.line(54, 40, 8.5 * 72 - 54, 40)
        self.restoreState()


CASES = [
    {
        "num": 1,
        "title": "Case 1 · \"Orders peak in Q1 and collapse every year — a clear annual cycle\"",
        "file": "case01_orders_stringdate.csv",
        "rebuild_fig": "case01_rebuild.png",
        "redesign_fig": "case01_redesign.png",
        "self_check": "24 points; drops 958 (Dec 24 -> Feb 24) and 978 (Dec 25 -> Feb 25).",
        "conclusion": "Orders exhibit a severe, recurring annual collapse after Q1, implying a structural seasonal vulnerability in company demand.",
        "decoy": "Decoy Objection: The sample size is too small (n=24) or axis scaling exaggerates standard seasonal retail patterns. Refutation from data: The y-axis starts at zero, n=24 covers two complete years, and there is zero physical seasonality in the business. The decoy falsely assumes the data was recorded in calendar sequence.",
        "mechanism": "Lexicographic String Sort on Unpadded Month Strings (YYYY-M). The analyst sorted the DataFrame by the string column `month`. Without leading zero padding, ASCII sorting places '2024-10', '2024-11', and '2024-12' immediately after '2024-1' and before '2024-2'. The apparent 'peak' is December (5,259 in 2024; 6,405 in 2025) and the 'collapse' is jumping from December back to February (4,301 in 2024, drop of 958; 5,427 in 2025, drop of 978). In true chronological time, orders are strictly monotonically increasing every single month without a single drop.",
        "redesign_desc": "Parsed to DatetimeIndex (`pd.to_datetime`), chronologically sorted, formatted date axis (%b %Y), banked to 45° via `tslib.banked_figsize()`. Proves uninterrupted secular business expansion from 4,200 to 6,405 orders/month."
    },
    {
        "num": 2,
        "title": "Case 2 · \"Sales grew steadily, 22%, across the quarter\"",
        "file": "case02_shop_closed.csv",
        "rebuild_fig": "case02_rebuild.png",
        "redesign_fig": "case02_redesign.png",
        "self_check": "69 points; first 207, last 253, fitted least-squares line shows +22.2% rise.",
        "conclusion": "Store revenue achieved smooth, continuous, steady +22% compound expansion across the entire first quarter.",
        "decoy": "Decoy Objection: Correlation is not causation or random daily sales volatility invalidates the linear fit. Refutation from data: The least-squares fit across row index has positive slope (+0.68k/row), but looking at rows conceals that the x-axis does not represent equal intervals of elapsed time.",
        "mechanism": "Calendar Gaps / Hidden Store Closure. The analyst plotted sales against row index (`range(len(df))`) claiming dates are 'just labels'. Q1 2025 contains 90 calendar days, but the file contains only 69 trading rows. Exactly 21 consecutive days are missing from Feb 3 to Feb 23, 2025 (a 3-week store shutdown). Furthermore, pre-closure sales were flat/declining (mean 196.2k, slope -0.16k/d), while post-closure sales reopened at a higher plateau (mean 252.3k, slope +0.23k/d). Bridging row indices concealed 3 weeks of zero revenue and masked an abrupt operational regime change as 'steady growth'.",
        "redesign_desc": "Reindexed to a full calendar DatetimeIndex (`tslib.reindex_full`). Matplotlib explicitly breaks the line across the 21 missing days (Slide 13). Shaded annotation highlights the 3-week shutdown, separating pre-closure from post-reopening trends."
    },
    {
        "num": 3,
        "title": "Case 3 · \"Peak load jumped 43% overnight on 1 July\"",
        "file": "case03_bandwidth_levels.csv",
        "rebuild_fig": "case03_rebuild.png",
        "redesign_fig": "case03_redesign.png",
        "self_check": "June daily sum mean ~8,782; July daily sum mean ~12,543 (+42.8% step).",
        "conclusion": "System peak concurrent user load exploded by 43% instantaneously at the start of July, requiring urgent infrastructure capacity expansion.",
        "decoy": "Decoy Objection: A sudden summer promotional campaign or holiday usage spike drove the surge. Refutation from data: The +43% shift is a permanent, rigid step function lasting every single day of July, which no marketing campaign could sustain with zero variance.",
        "mechanism": "Level Variable Resampling with sum() Under Irregular Sampling Coverage. `concurrent_users` is an instantaneous state (LEVEL: users connected at that specific hour), NOT a flow of arrivals. Slide 12 rule: 'Never resample a level with sum()'. In June, the logger operated intermittently, recording only 12 to 20 hours per day (mean 16.38 hours/day). On July 1, logging switched to 24/7 continuous operation (exactly 24 hours/day). Summing 16 hours in June vs 24 hours in July mechanically created a +42.8% artifact (24 / 16.38 = 1.465). In reality, mean concurrent users actually fell slightly (535.9 -> 522.6, -2.5%) and peak daily load was constant (779 -> 808, +3.7%).",
        "redesign_desc": "Two-panel layout: Panel 1 displays daily mean and daily peak concurrent users using `.mean()` and `.max()` (proving stable load ~800 users). Panel 2 plots hours recorded per day, directly exposing the logger coverage change from 16h to 24h/day."
    },
    {
        "num": 4,
        "title": "Case 4 · \"The new checkout flow started working on 7 September\"",
        "file": "case04_intervention_lag.csv",
        "rebuild_fig": "case04_rebuild.png",
        "redesign_fig": "case04_redesign.png",
        "self_check": "31-day trailing rolling mean bottoms out on 2025-09-07 (conversion 3.13%).",
        "conclusion": "The product checkout redesign deployed in late summer failed to produce results until an abrupt turnaround on 7 September.",
        "decoy": "Decoy Objection: The 31-day rolling window is over-smoothed or day-to-day conversion noise masks the real turnaround date. Refutation from data: Smoothing successfully filtered high-frequency daily noise, but the analyst misread the timestamp off an asymmetric filter.",
        "mechanism": "Trailing Moving Average Arithmetic Phase Lag. A trailing rolling mean looks purely backward over the previous W=31 periods. By basic signal processing arithmetic, a symmetric shift in underlying mean produces a trailing filter lag of exactly (W - 1) // 2 = 15 days (`tslib.lag_at_turn()`). The trailing mean cannot register the turnaround until 15 days of improved data enter the window. In the data, the true turnaround occurred on 2025-08-23 (as proven by a 31-day centred rolling mean and raw inflection). The intervention succeeded 15 days earlier than reported.",
        "redesign_desc": "Comparative time-series displaying raw series in muted grey, 31-day trailing mean (trough Sept 7), and honest 31-day centred rolling mean (trough Aug 23), with the exact 15-day phase lag explicitly annotated between them."
    },
    {
        "num": 5,
        "title": "Case 5 · \"Revenue has fallen for six straight months\"",
        "file": "case05_revenue_window.csv",
        "rebuild_fig": "case05_rebuild.png",
        "redesign_fig": "case05_redesign.png",
        "self_check": "7 points (May to Nov 2025); 158.8 down to 92.2 (-41.9% fall), y-axis from zero.",
        "conclusion": "The company's commercial model is collapsing, experiencing an alarming six-month secular revenue contraction.",
        "decoy": "Decoy Objection: The y-axis baseline is truncated or n=7 is too small a statistical sample. Refutation from data: The recipe explicitly sets the y-axis from zero (no truncation), and n=7 represents seven full operational months. The error is temporal framing, not graphic ink.",
        "mechanism": "Cherry-Picked Temporal Window Confounding Annual Seasonality with Trend. The analyst isolated May–Nov 2025, which corresponds exactly to the predictable summer-to-winter annual seasonal downswing. The complete 36-month dataset (2023–2025) demonstrates that revenue peaks in May/June and troughs in November every year. Crucially, on a Year-over-Year (YoY) basis, every single month in 2025 is higher than 2024, and 2024 is higher than 2023. November 2025 (92.2M) was +9.2% above Nov 2024 (84.4M) and +22.1% above Nov 2023 (75.5M). Annual revenue expanded +9.8% YoY in 2025 (1,496.9M vs 1,363.9M).",
        "redesign_desc": "Dual-panel redesign: Panel 1 plots the complete 3-year history (36 months) with a 12-month rolling mean exposing secular growth (+9.8% YoY). Panel 2 shows a monthly Cycle Plot (months 1–12), proving 2025 curves sit strictly above 2023 and 2024."
    },
    {
        "num": 6,
        "title": "Case 6 · \"Orders collapsed in October\"",
        "file": "case06_monthly_partial.csv",
        "rebuild_fig": "case06_rebuild.png",
        "redesign_fig": "case06_redesign.png",
        "self_check": "10 bars; September is 10,805, October is 4,041 (37.4% of September).",
        "conclusion": "Order volume suffered a catastrophic 63% crash in October, signaling sudden consumer abandonment.",
        "decoy": "Decoy Objection: Post-summer holiday seasonality or adverse macro conditions depressed October demand. Refutation from data: Prior months showed consistent monthly order volumes between 8,600 and 11,000 orders.",
        "mechanism": "Partial Tail Flow Aggregation. The dataset terminates on October 11, 2025 (`partial_tail: True` in `tslib.audit_index()`). October contains only 11 days of recorded transactions, compared to 30 complete days in September. Aggregating flows with `.sum()` directly compared 11 days against 30 days. On a normalized daily basis, September averaged 360.2 orders/day (10,805 / 30), whereas October averaged 367.4 orders/day (4,041 / 11) — a +2.0% increase! October was operating at an all-time record run-rate.",
        "redesign_desc": "Bar chart of daily average orders per month (`.mean()`), with October's bar highlighted in purple and explicitly annotated as '11 days only (367/day)'. Eliminates the partial period distortion."
    },
    {
        "num": 7,
        "title": "Case 7 · \"Product D has been erratic since mid-2024\"",
        "file": "case07_stacked_products.csv",
        "rebuild_fig": "case07_rebuild.png",
        "redesign_fig": "case07_redesign.png",
        "self_check": "Total stacked envelope runs between 548.3 and 708.7 PKR m.",
        "conclusion": "Product D exhibits severe commercial volatility and erratic revenue instability, requiring urgent product portfolio restructuring.",
        "decoy": "Decoy Objection: Total company revenue is shrinking or Product D has violent seasonal spikes. Refutation from data: Total company revenue is roughly bounded between 550M and 710M, but looking at stacked ribbons distorts component attribution.",
        "mechanism": "Variable Baseline Inheritance in Stacked Area Charts. In a stacked area chart, upper layers sit on a fluctuating baseline formed by the cumulative sum of all layers beneath them. Product D is stacked on top of Product A, B, and C. Human perception evaluates the top ribbon boundary relative to the horizontal axis rather than computing ribbon thickness. Product B experienced massive operational swings since mid-2024 (SD = 35.61, range 83.9M to 250.6M), and its violent wiggles were transmitted to Product D's top boundary. Product D is actually the most stable product in the entire company (SD = 3.55, mean 100.3M, range 94.0M to 106.3M).",
        "redesign_desc": "Small Multiples / Faceted line charts on an identical common y-axis (0–300M). Instantly reveals Product D is a virtual flat line (SD=3.55), while isolating Product B as the sole source of portfolio instability (SD=35.61)."
    },
    {
        "num": 8,
        "title": "Case 8 · \"Paid search drives 43% of our customers\"",
        "file": "case08_channel_attrib.csv",
        "rebuild_fig": "case08_rebuild.png",
        "redesign_fig": "case08_redesign.png",
        "self_check": "Search 42.6%, Social 32.3%, Email 27.5%, Direct 28.6% (Sum = 131.0%).",
        "conclusion": "Paid search commands a dominant 42.6% share of all customer acquisition, justifying allocating the majority of marketing budget to search.",
        "decoy": "Decoy Objection: Pie charts are poor because angle judgments are inaccurate, or search captures high intent rather than incremental acquisition. Refutation from data: The objection is not perceptual angle inaccuracy; the chart is mathematically illegal before any drawing happens.",
        "mechanism": "Non-Mutually Exclusive Categories Violating Part-to-Whole Legality (Slide 32). In multi-touch attribution, a single customer can be touched by multiple marketing channels prior to purchase. Exactly 1,105 customers (27.6% of the 4,000 cohort) were touched by 2 or more channels (`tslib.exclusivity_check()` fails: `exclusive: False`). The percentages sum to 130.98% (> 100%). A pie chart forcibly normalizes slice angles to 360°, distorting true reach and fabricating false exclusivity.",
        "redesign_desc": "Sorted horizontal bar chart displaying channel reach percentage on a common 0–50% linear scale with values printed. Clearly labeled as '% of customers touched (multi-touch)', with a subtitle declaring that 27.6% of customers touched multiple channels."
    },
    {
        "num": 9,
        "title": "Case 9 · \"Premium is now 38% of revenue — a record\"",
        "file": "case09_premium_share.csv",
        "rebuild_fig": "case09_rebuild.png",
        "redesign_fig": "case09_redesign.png",
        "self_check": "Premium share rises from 24.0% (2024Q1) to 38.0% (2025Q4).",
        "conclusion": "The premium tier strategy is a triumphant success, expanding to capture an all-time record 38% of total company revenue.",
        "decoy": "Decoy Objection: The y-axis is truncated or quarterly variations are within normal commercial variance. Refutation from data: The y-axis starts at zero, and the trend line is smooth and unbroken across 8 quarters.",
        "mechanism": "Ratio Fallacy / Denominator Collapse. The ratio Premium / Total Revenue rose from 24.0% to 38.0% solely because Total Revenue collapsed by -40.0% (from 1,000M down to 600M PKR), driven by Standard/Other revenue crashing by -51.1% (from 760M to 372M PKR). Premium revenue did not grow at all — it fell by -5.0% (from 240M down to 228M PKR). The analyst celebrated an optical 'record share' while the company was in severe commercial contraction.",
        "redesign_desc": "Dual-panel redesign: Panel 1 presents absolute stacked revenue bars (Premium in teal, Other in muted grey) with total revenue trajectory line, proving total enterprise collapse. Panel 2 shows component growth rates (-5.0% Premium vs -51.1% Other)."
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
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#D55E00"),
        spaceBefore=8,
        spaceAfter=6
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
    story.append(Paragraph("<b>Course:</b> CDB601220 Data Visualization (Week 4) &nbsp;|&nbsp; <b>Total Marks:</b> 36 &nbsp;|&nbsp; <b>CLO Coverage:</b> CLO2 (Competence)<br/>"
                           "<i>Every chart below was arithmetically correct, yet fundamentally misleading before any drawing occurred. For each case, this audit reports the published claim, hits the self-check number, refutes the decoy objection with empirical proof, names the root statistical mechanism, and presents an honest redesign.</i>", subtitle_style))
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
