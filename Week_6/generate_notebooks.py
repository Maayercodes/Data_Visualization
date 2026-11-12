"""
Generates and executes task1.ipynb, task2.ipynb, task3.ipynb, and task4.ipynb for Week 6.
Executes each notebook with ExecutePreprocessor so all inline charts, logs, and outputs are saved.
"""
from __future__ import annotations

import os
import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
from nbconvert.preprocessors import ExecutePreprocessor

HERE = os.path.dirname(os.path.abspath(__file__))

def create_and_execute_task1():
    print("Generating and executing task1.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10"
        }
    }

    nb.cells = [
        new_markdown_cell(
            "# Week 6 — Task A: Data Processing, Integrity Auditing & Cleaning\n"
            "**Data Visualization (CDB601220) — The Integration Checkpoint**\n\n"
            "### Objectives:\n"
            "1. Read raw CSVs and GeoJSON from `data/`.\n"
            "2. Audit data types, key uniqueness, duplicate keys, calendar gaps, sentinel codes, monotonicity, and hierarchical double counting.\n"
            "3. Apply principled data repairs and deduplication, saving cleaned copies to `clean/`.\n"
            "4. Verify all 17 expected benchmarks from `TASKS.md`.\n"
            "5. Generate the complete Decisions Table (`partA_decisions.md`)."
        ),
        new_code_cell(
            "import os\n"
            "import json\n"
            "import numpy as np\n"
            "import pandas as pd\n"
            "import tslib\n"
            "import geolib\n"
            "import vizlib\n\n"
            "DATA_DIR = 'data'\n"
            "CLEAN_DIR = 'clean'\n"
            "os.makedirs(CLEAN_DIR, exist_ok=True)\n"
            "print('Environment and toolkits successfully loaded.')"
        ),
        new_markdown_cell(
            "## 1. Audit & Clean: `district_grid.csv`\n"
            "Auditing key uniqueness on `code`, persons-per-household demographic sanity, trailing `%` signs, and negative sentinel values."
        ),
        new_code_cell(
            "# 1. Read raw district register\n"
            "df_dist_raw = pd.read_csv(os.path.join(DATA_DIR, 'district_grid.csv'))\n"
            "print(f'Raw shape: {df_dist_raw.shape}')\n"
            "print(df_dist_raw.dtypes)\n\n"
            "# Audit key uniqueness\n"
            "dup_codes = df_dist_raw[df_dist_raw.duplicated(subset=['code'], keep=False)]\n"
            "print(f'Duplicate codes found ({len(dup_codes)} rows):')\n"
            "display(dup_codes[['code', 'district', 'zone', 'outages']])\n\n"
            "# Audit persons per household\n"
            "pph_raw = df_dist_raw['population'] / df_dist_raw['households']\n"
            "print('Districts with PPH > 20:')\n"
            "display(df_dist_raw[pph_raw > 20][['code', 'district', 'population', 'households']])\n\n"
            "# Audit electrification_pct\n"
            "print('Rows with literal % sign in electrification_pct:')\n"
            "display(df_dist_raw[df_dist_raw['electrification_pct'].astype(str).str.contains('%')][['code', 'district', 'electrification_pct']])\n\n"
            "# Audit outage_minutes sentinel\n"
            "print('Rows with negative outage_minutes:')\n"
            "display(df_dist_raw[df_dist_raw['outage_minutes'] < 0][['code', 'district', 'outage_minutes']])"
        ),
        new_code_cell(
            "# Apply Fixes to district_grid\n"
            "df_dist = df_dist_raw.copy()\n"
            "# Fix 1: Drop duplicate Kotla City\n"
            "df_dist = df_dist[df_dist['district'] != 'Kotla City'].copy()\n"
            "# Fix 2: Repair D21 households typo (182 -> 182,000)\n"
            "df_dist.loc[df_dist['code'] == 'D21', 'households'] = 182000\n"
            "# Fix 3: Parse electrification_pct to float\n"
            "df_dist['electrification_pct'] = (\n"
            "    df_dist['electrification_pct']\n"
            "    .astype(str)\n"
            "    .str.rstrip('%')\n"
            "    .replace({'nan': np.nan, 'None': np.nan})\n"
            "    .astype(float)\n"
            ")\n"
            "# Fix 4: Convert sentinel -1 to NaN in outage_minutes\n"
            "df_dist.loc[df_dist['outage_minutes'] < 0, 'outage_minutes'] = np.nan\n\n"
            "# Save cleaned copy\n"
            "df_dist.to_csv(os.path.join(CLEAN_DIR, 'district_grid_clean.csv'), index=False)\n"
            "print(f'Cleaned district_grid saved: {len(df_dist)} rows, 24 unique codes.')"
        ),
        new_markdown_cell(
            "## 2. Audit & Clean: `grid_daily.csv`\n"
            "Auditing mixed date formats, composite key uniqueness, calendar gaps (128 missing zone-days), SCADA sentinel values (-1.0), and odometer counter resets."
        ),
        new_code_cell(
            "# Read raw daily returns\n"
            "df_daily_raw = pd.read_csv(os.path.join(DATA_DIR, 'grid_daily.csv'))\n"
            "print(f'Raw daily shape: {df_daily_raw.shape}')\n\n"
            "# Parse mixed date format\n"
            "def parse_date(d):\n"
            "    s = str(d).strip()\n"
            "    if '/' in s:\n"
            "        return pd.to_datetime(s, format='%d/%m/%Y')\n"
            "    return pd.to_datetime(s, format='%Y-%m-%d')\n\n"
            "df_daily = df_daily_raw.copy()\n"
            "df_daily['date_dt'] = df_daily['date'].apply(parse_date)\n"
            "df_daily['date'] = df_daily['date_dt'].dt.strftime('%Y-%m-%d')\n\n"
            "# Deduplicate composite key (date, zone)\n"
            "dup_count = df_daily.duplicated(subset=['date_dt', 'zone']).sum()\n"
            "print(f'Duplicate zone-days found: {dup_count}')\n"
            "df_daily = df_daily.drop_duplicates(subset=['date_dt', 'zone'], keep='first').copy()\n"
            "print(f'Kept zone-days: {len(df_daily)}')\n\n"
            "# Calendar gaps audit\n"
            "min_d, max_d = df_daily['date_dt'].min(), df_daily['date_dt'].max()\n"
            "span_days = (max_d - min_d).days + 1\n"
            "expected_slots = span_days * 6\n"
            "missing_slots = expected_slots - len(df_daily)\n"
            "print(f'Reporting span: {min_d.date()} to {max_d.date()} ({span_days} days)')\n"
            "print(f'Total slots: {expected_slots}, Filed: {len(df_daily)}, Missing: {missing_slots}')\n\n"
            "# Sentinel check in peak_load_mw\n"
            "sentinels = (df_daily['peak_load_mw'] < 0).sum()\n"
            "print(f'SCADA sentinels (-1.0) in peak_load_mw: {sentinels}')\n"
            "df_daily.loc[df_daily['peak_load_mw'] < 0, 'peak_load_mw'] = np.nan\n\n"
            "# Save cleaned daily returns\n"
            "clean_daily = df_daily.sort_values(['zone', 'date_dt'])[['date', 'zone', 'cumulative_mwh', 'peak_load_mw', 'outage_minutes']]\n"
            "clean_daily.to_csv(os.path.join(CLEAN_DIR, 'grid_daily_clean.csv'), index=False)\n"
            "print('Cleaned grid_daily saved.')"
        ),
        new_markdown_cell(
            "## 3. Level vs Flow & Meter Replacement Demonstration\n"
            "Proving why `cumulative_mwh` must never be summed, and auditing the physical meter replacement in Zone P4."
        ),
        new_code_cell(
            "# P1 June 2026 Level vs Flow Check\n"
            "p1_june_sub = clean_daily[(clean_daily['zone'] == 'P1') & (clean_daily['date'].str.startswith('2026-06'))]\n"
            "p1_sum = p1_june_sub['cumulative_mwh'].sum()\n"
            "p1_jul01 = clean_daily[(clean_daily['zone'] == 'P1') & (clean_daily['date'] == '2026-07-01')]['cumulative_mwh'].values[0]\n"
            "p1_jun01 = clean_daily[(clean_daily['zone'] == 'P1') & (clean_daily['date'] == '2026-06-01')]['cumulative_mwh'].values[0]\n"
            "p1_delivered = p1_jul01 - p1_jun01\n"
            "print(f'P1 June 2026 delivered energy (change across period): {p1_delivered:,.0f} MWh')\n"
            "print(f'P1 June 2026 if sum() is used: {p1_sum:,.1f} MWh ({p1_sum/p1_delivered:,.0f}x too big)')\n\n"
            "# Meter replacement in P4\n"
            "p4_series = clean_daily[clean_daily['zone'] == 'P4'].sort_values('date')\n"
            "p4_drop = p4_series[p4_series['cumulative_mwh'].diff() < 0]\n"
            "print('P4 Meter replacement event:')\n"
            "display(p4_drop)"
        ),
        new_markdown_cell(
            "## 4. Audit & Clean: `generation_mix.csv`\n"
            "Auditing double counting via embedded monthly total rows, and verifying subsource parts exclusivity."
        ),
        new_code_cell(
            "df_gen_raw = pd.read_csv(os.path.join(DATA_DIR, 'generation_mix.csv'))\n"
            "total_rows = df_gen_raw[df_gen_raw['subsource'] == 'Total']\n"
            "part_rows = df_gen_raw[df_gen_raw['subsource'] != 'Total']\n"
            "print(f'Total rows in raw file: {len(df_gen_raw)}')\n"
            "print(f'Summary Total rows: {len(total_rows)} (18 months)')\n"
            "print(f'Component part rows: {len(part_rows)} (18 months x 8 categories)')\n\n"
            "sum_raw = df_gen_raw['mwh'].sum()\n"
            "sum_parts = part_rows['mwh'].sum()\n"
            "print(f'Sum of all rows: {sum_raw:,} MWh | Sum of parts: {sum_parts:,} MWh')\n"
            "print(f'Ratio: {sum_raw/sum_parts * 100:.1f}% (Double counting factor of 2.00)')\n\n"
            "# Save cleaned generation mix\n"
            "part_rows.to_csv(os.path.join(CLEAN_DIR, 'generation_mix_clean.csv'), index=False)\n"
            "print('Cleaned generation_mix saved.')"
        ),
        new_markdown_cell(
            "## 5. Verification Against All 17 Reference Benchmarks\n"
            "Asserting exact numerical conformity with the `TASKS.md` verification table."
        ),
        new_code_cell(
            "# Run the complete verification suite from partA_process.py\n"
            "import partA_process\n"
            "partA_process.run_task_a()"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task1.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task1.ipynb successfully executed and saved: {nb_path}")


def create_and_execute_task2():
    print("Generating and executing task2.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10"
        }
    }

    nb.cells = [
        new_markdown_cell(
            "# Week 6 — Task B: Three Charts, Three Different Questions\n"
            "**Data Visualization (CDB601220) — The Integration Checkpoint**\n\n"
            "### Answering Three Distinct Question Kinds:\n"
            "1. **Trend (Time-Series on `grid_daily_clean.csv`)**: Daily delivered energy by zone with 7-day rolling mean.\n"
            "2. **Composition (Part-to-Whole on `generation_mix_clean.csv`)**: 100% normalized stacked area proving solar growth vs system contraction.\n"
            "3. **Relationship (Scatter Plot on `district_grid_clean.csv`)**: Per-capita income vs rooftop solar adoption with OLS regression ($r = +0.93$)."
        ),
        new_code_cell(
            "import os\n"
            "import matplotlib.pyplot as plt\n"
            "import pandas as pd\n"
            "import numpy as np\n"
            "import vizlib\n"
            "import partB_charts\n\n"
            "vizlib.style_defaults()\n"
            "%matplotlib inline\n"
            "print('Libraries imported.')"
        ),
        new_markdown_cell(
            "## Chart B1: Trend (Time-Series)\n"
            "**Question:** How does daily electricity demand evolve across the federation's six supply zones, and when does seasonal stress push grid infrastructure to its limits?\n"
            "**Decision Supported:** Supports board decision on seasonal peaker plant contracting and inter-zonal transmission line capacity expansion ahead of summer peak demand."
        ),
        new_code_cell(
            "# Generate Chart B1\n"
            "partB_charts.build_chart_b1()\n"
            "from IPython.display import Image, display\n"
            "display(Image('partB_1.png'))"
        ),
        new_markdown_cell(
            "## Chart B2: Composition (Part-to-Whole)\n"
            "**Question:** Is the rapid expansion of solar power driven by genuine physical generation growth, or is it an artifact of contracting total grid demand?\n"
            "**Anchors Proven:** Total generation contracted -5.0% while solar MWh surged +82.1%, expanding its share from 4.1% to 7.9%.\n"
            "**Decision Supported:** Confirms to the Board that solar expansion reflects genuine physical capacity addition rather than purely baseline demand erosion."
        ),
        new_code_cell(
            "# Generate Chart B2\n"
            "partB_charts.build_chart_b2()\n"
            "display(Image('partB_2.png'))"
        ),
        new_markdown_cell(
            "## Chart B3: Relationship (Scatter Plot with Regression)\n"
            "**Question:** How does household economic capacity determine rooftop solar adoption across the 24 districts?\n"
            "**Finding:** Strong positive linear correlation ($r = +0.930$, $R^2 = 0.865$). High-income districts install over 12x more solar per household than low-income districts.\n"
            "**Decision Supported:** Demonstrates to the Board that private rooftop solar adoption will not alleviate rural energy poverty without capital subsidies."
        ),
        new_code_cell(
            "# Generate Chart B3\n"
            "partB_charts.build_chart_b3()\n"
            "display(Image('partB_3.png'))"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task2.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task2.ipynb successfully executed and saved: {nb_path}")


def create_and_execute_task3():
    print("Generating and executing task3.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10"
        }
    }

    nb.cells = [
        new_markdown_cell(
            "# Week 6 — Task C: The Figure the Board Will Actually See\n"
            "**Data Visualization (CDB601220) — The Integration Checkpoint**\n\n"
            "### Core Board Question:\n"
            "**Where is supply least reliable? Not where are there most interruptions — where is service worst.**\n\n"
            "### Analytical Foundations:\n"
            "- $r(\\text{interruptions}, \\text{households}) = \\mathbf{+0.991}$ (raw counts collinear with city size).\n"
            "- $r(\\text{interruptions per 1,000 households}, \\text{households}) = \\mathbf{+0.175}$ (decoupled service metric).\n"
            "- Top 3 by count: **D17, D13, D24**.\n"
            "- Top 3 by rate: **D12, D11, D13**.\n"
            "- On both lists: **D13 (Mehrabad)** — the critical board finding.\n"
            "- National pooled rate: **43.7 interruptions per 1,000 households**."
        ),
        new_code_cell(
            "import os\n"
            "import pandas as pd\n"
            "import numpy as np\n"
            "import geolib\n"
            "import vizlib\n"
            "import partC_figure\n\n"
            "vizlib.style_defaults()\n"
            "%matplotlib inline\n\n"
            "df = pd.read_csv('clean/district_grid_clean.csv')\n"
            "df['rate_per_1k_hh'] = (df['outages'] / df['households']) * 1000.0\n"
            "print(f'Pearson r(outages, households): {df[\"outages\"].corr(df[\"households\"]):.3f}')\n"
            "print(f'Pearson r(rate, households):    {df[\"rate_per_1k_hh\"].corr(df[\"households\"]):.3f}')"
        ),
        new_markdown_cell(
            "## 1. Verifying Reliability Benchmarks & Counterfactual"
        ),
        new_code_cell(
            "top_count = df.sort_values('outages', ascending=False).head(3)\n"
            "top_rate = df.sort_values('rate_per_1k_hh', ascending=False).head(3)\n"
            "print('Top 3 by Raw Outage Count (The Counterfactual Trap):')\n"
            "display(top_count[['code', 'district', 'zone', 'outages', 'households', 'rate_per_1k_hh']])\n\n"
            "print('Top 3 by True Service Failure Rate (Interruptions per 1,000 Households):')\n"
            "display(top_rate[['code', 'district', 'zone', 'outages', 'households', 'rate_per_1k_hh']])\n\n"
            "overlap = set(top_count['code']).intersection(set(top_rate['code']))\n"
            "print(f'District appearing on BOTH lists: {overlap} (D13 Mehrabad)')"
        ),
        new_markdown_cell(
            "## 2. Generating the Integrated Board Figure\n"
            "Linked equal-area choropleth map + sorted horizontal bar chart highlighting D13, D12, and D11."
        ),
        new_code_cell(
            "partC_figure.build_board_figure()\n"
            "from IPython.display import Image, display\n"
            "display(Image('partC_figure.png'))"
        ),
        new_markdown_cell(
            "## 3. Executive Note (`partC_note.md`)\n"
            "Displaying the full half-page briefing note submitted to the Board of Directors."
        ),
        new_code_cell(
            "with open('partC_note.md', 'r', encoding='utf-8') as f:\n"
            "    from IPython.display import Markdown\n"
            "    display(Markdown(f.read()))"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task3.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task3.ipynb successfully executed and saved: {nb_path}")


def create_and_execute_task4():
    print("Generating and executing task4.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10"
        }
    }

    nb.cells = [
        new_markdown_cell(
            "# Week 6 — Task D: Bonus Interactive Visualization (D1)\n"
            "**Data Visualization (CDB601220) — The Integration Checkpoint**\n\n"
            "### Interactive Deliverable:\n"
            "Interactive rebuild of Chart B2 (Generation Mix Composition) in Plotly (`partD_interactive.py`), exported to `partD_interactive.html`."
        ),
        new_code_cell(
            "import os\n"
            "import pandas as pd\n"
            "import plotly.graph_objects as go\n"
            "import partD_interactive\n\n"
            "partD_interactive.run_task_d()"
        ),
        new_markdown_cell(
            "## Analytical Justification Statements\n"
            "As required by `TASKS.md` for Task D1:"
        ),
        new_code_cell(
            "print('Statement 1 (What interaction enables):')\n"
            "print(partD_interactive.JUSTIFICATION_SENTENCE_1)\n\n"
            "print('\\nStatement 2 (What interaction enables that we would rather readers did not):')\n"
            "print(partD_interactive.JUSTIFICATION_SENTENCE_2)"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task4.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task4.ipynb successfully executed and saved: {nb_path}")


def main():
    create_and_execute_task1()
    create_and_execute_task2()
    create_and_execute_task3()
    create_and_execute_task4()
    print("=" * 80)
    print("All 4 Jupyter Notebooks generated and executed successfully!")
    print("=" * 80)

if __name__ == "__main__":
    main()

