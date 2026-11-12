"""
Generates and executes task1.ipynb through task5.ipynb for Week 7.
Executes each notebook with ExecutePreprocessor so all inline figures, tables, and outputs are saved.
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
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.10"}
    }
    nb.cells = [
        new_markdown_cell(
            "# Week 7 — Task A: Data Processing, Integrity Auditing & Cleaning\n"
            "**Federal Transit Authority — The Dashboard Integration Checkpoint**\n\n"
            "### Objectives:\n"
            "1. Read the four raw CSVs and GeoJSON from `data/`.\n"
            "2. Audit data types, administrative scopes, keys, sentinels, calendar completeness, and double counting.\n"
            "3. Apply principled data repairs and deduplications, saving cleaned copies to `clean/`.\n"
            "4. Verify all 23+ expected benchmarks from `TASKS.md`.\n"
            "5. Run `dashlib.channel_conflicts()` and `vizlib.cvd_report()`.\n"
            "6. Generate `partA_decisions.md`."
        ),
        new_code_cell(
            "import os\n"
            "import json\n"
            "import pandas as pd\n"
            "import numpy as np\n"
            "import dashlib\n"
            "import geolib\n"
            "import vizlib\n"
            "import partA_process\n\n"
            "print('Environment and toolkits successfully loaded.')"
        ),
        new_markdown_cell(
            "## 1. Running the Automated Audit & Cleaning Suite\n"
            "Executes `partA_process.run_task_a()` to perform the 14-defect audit and verify all reference checks."
        ),
        new_code_cell(
            "partA_process.run_task_a()"
        ),
        new_markdown_cell(
            "## 2. Inspecting the Cleaned Datasets\n"
            "Displaying previews and summaries of all four cleaned tables."
        ),
        new_code_cell(
            "df_dt = pd.read_csv('clean/district_transit_clean.csv')\n"
            "df_rt = pd.read_csv('clean/routes_clean.csv')\n"
            "df_rd = pd.read_csv('clean/ridership_daily_clean.csv')\n"
            "df_fr = pd.read_csv('clean/fare_revenue_clean.csv')\n\n"
            "print('District register shape:', df_dt.shape)\n"
            "print('Route table shape:      ', df_rt.shape)\n"
            "print('Daily returns shape:    ', df_rd.shape)\n"
            "print('Fare revenue shape:     ', df_fr.shape)\n\n"
            "display(df_dt.head(4))\n"
            "display(df_rt.head(4))"
        ),
        new_markdown_cell(
            "## 3. Decisions Table (`partA_decisions.md`)"
        ),
        new_code_cell(
            "from IPython.display import Markdown, display\n"
            "with open('partA_decisions.md', 'r', encoding='utf-8') as f:\n"
            "    display(Markdown(f.read()))"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task1.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task1.ipynb successfully executed: {nb_path}")


def create_and_execute_task2():
    print("Generating and executing task2.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.10"}
    }
    nb.cells = [
        new_markdown_cell(
            "# Week 7 — Task B: The Static Spine (Four Charts, Four Questions)\n"
            "**Federal Transit Authority — Dashboard Integration Checkpoint**\n\n"
            "### Four Distinct Question Kinds:\n"
            "1. **Trend (Time-Series on `ridership_daily_clean.csv`)**: Daily boardings by mode, 7-day rolling mean, with February gap and September partial period.\n"
            "2. **Composition / Hierarchy (Part-to-Whole on `fare_revenue_clean.csv`)**: 100% stacked bar comparing journey share vs revenue share (Metro 48.3 PKR vs Bus 26.1 PKR).\n"
            "3. **Spatial Comparison (Normalized Choropleth on `district_transit_clean.csv`)**: Annual boardings per 1,000 residents across 24 districts.\n"
            "4. **Relationship (Scatter on `routes_clean.csv`)**: Operating cost recovery vs public subsidy per journey across transit modes."
        ),
        new_code_cell(
            "import os\n"
            "import matplotlib.pyplot as plt\n"
            "import pandas as pd\n"
            "import partB_charts\n"
            "from IPython.display import Image, display\n\n"
            "print('Toolkits and modules loaded.')"
        ),
        new_markdown_cell(
            "## Chart B1: Trend (Time-Series on Daily Ridership)\n"
            "**Question:** How did daily boardings evolve across modes, and when did system disruptions occur?\n"
            "**Finding:** Metro doubled (+99.5%) to overtake Bus; 14-day February SCADA outage preserved as gap break."
        ),
        new_code_cell(
            "partB_charts.build_chart_b1()\n"
            "display(Image('partB_1.png'))"
        ),
        new_markdown_cell(
            "## Chart B2: Composition (Part-to-Whole on Farebox Revenue)\n"
            "**Question:** Did revenue growth (+26.9%) stem from increased ridership or from modeshift to rail?\n"
            "**Finding:** Metro generates 49.4% of journeys but 58.8% of revenue (earning 48.3 vs 26.1 PKR/trip)."
        ),
        new_code_cell(
            "partB_charts.build_chart_b2()\n"
            "display(Image('partB_2.png'))"
        ),
        new_markdown_cell(
            "## Chart B3: Normalized Spatial Map (Per-Capita Transit Reliance)\n"
            "**Question:** Where is transit dependency highest across the federation?\n"
            "**Finding:** Rates peak in peripheral districts D12 Lashkar (30.7k) and D21 Ushkan (28.1k)."
        ),
        new_code_cell(
            "partB_charts.build_chart_b3()\n"
            "display(Image('partB_3.png'))"
        ),
        new_markdown_cell(
            "## Chart B4: Relationship (Route Recovery vs Subsidy)\n"
            "**Question:** How does route-level cost recovery relate to public subsidy per trip?\n"
            "**Finding:** Operating recovery varies 4x across modes; ferries require up to 51 PKR/trip subsidy."
        ),
        new_code_cell(
            "partB_charts.build_chart_b4()\n"
            "display(Image('partB_4.png'))"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task2.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task2.ipynb successfully executed: {nb_path}")


def create_and_execute_task3():
    print("Generating and executing task3.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.10"}
    }
    nb.cells = [
        new_markdown_cell(
            "# Week 7 — Task C: Interactive Chart & Interaction Contract\n"
            "**Federal Transit Authority — Dashboard Integration Checkpoint**\n\n"
            "### Objectives:\n"
            "1. Rebuild Task B's time-series chart in Plotly (`partC_interactive.py`).\n"
            "2. Export interactive HTML view (`partC_interactive.html`) and static default state PNG (`partC_default.png`).\n"
            "3. Formulate the Interaction Contract (`partC_contract.md`)."
        ),
        new_code_cell(
            "import os\n"
            "import partC_interactive\n"
            "from IPython.display import Image, display, Markdown\n\n"
            "partC_interactive.run_task_c()"
        ),
        new_markdown_cell(
            "## Static Export of Default State (`partC_default.png`)"
        ),
        new_code_cell(
            "display(Image('partC_default.png'))"
        ),
        new_markdown_cell(
            "## The Interaction Contract (`partC_contract.md`)"
        ),
        new_code_cell(
            "with open('partC_contract.md', 'r', encoding='utf-8') as f:\n"
            "    display(Markdown(f.read()))"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task3.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task3.ipynb successfully executed: {nb_path}")


def create_and_execute_task4():
    print("Generating and executing task4.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.10"}
    }
    nb.cells = [
        new_markdown_cell(
            "# Week 7 — Task D: The One Screen (The Executive Dashboard)\n"
            "**Federal Transit Authority — Dashboard Integration Checkpoint**\n\n"
            "### Dashboard Structure (5 Panels):\n"
            "- **Panel A (Top-Left):** Headline Punctuality KPI Tile (80.60%, +1.73 pts) with Reversal Alert.\n"
            "- **Panel B (Top-Right):** Rate Decomposition Bar Chart (within = -1.10 pts, mix = +2.82 pts).\n"
            "- **Panel C (Bottom-Left):** 18-Month Daily Boardings Trend by Mode.\n"
            "- **Panel D (Bottom-Middle):** Equal-Area Geographic Transit Reliance Map.\n"
            "- **Panel E (Bottom-Right):** Farebox Revenue vs Journey Share Stacked Comparison."
        ),
        new_code_cell(
            "import os\n"
            "import partD_screen\n"
            "from IPython.display import Image, display\n\n"
            "partD_screen.run_task_d()\n"
            "display(Image('partD_screen.png'))"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task4.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task4.ipynb successfully executed: {nb_path}")


def create_and_execute_task5():
    print("Generating and executing task5.ipynb ...")
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.10"}
    }
    nb.cells = [
        new_markdown_cell(
            "# Week 7 — Task E (Note) & Task F (Bonus Evaluation)\n"
            "**Federal Transit Authority — Dashboard Integration Checkpoint**\n\n"
            "### Section 1: Task E — The Executive Note (`partE_note.md`)\n"
            "Detailed briefing note to the Board covering parameter declarations, counterfactual analysis, and ethics clause."
        ),
        new_code_cell(
            "from IPython.display import Markdown, display, Image\n"
            "with open('partE_note.md', 'r', encoding='utf-8') as f:\n"
            "    display(Markdown(f.read()))"
        ),
        new_markdown_cell(
            "## Section 2: Task F2 — Empirical CVD Simulations & 5-Reader Testing\n"
            "Simulating Deuteranopia, Protanopia, and Tritanopia at the pixel level on `partD_screen.png` and reporting human reader findings."
        ),
        new_code_cell(
            "import partF_audit\n"
            "partF_audit.run_task_f()\n\n"
            "print('Deuteranopia Simulation (partF_cvd_deutan.png):')\n"
            "display(Image('partF_cvd_deutan.png'))\n\n"
            "print('Protanopia Simulation (partF_cvd_protan.png):')\n"
            "display(Image('partF_cvd_protan.png'))\n\n"
            "print('Tritanopia Simulation (partF_cvd_tritan.png):')\n"
            "display(Image('partF_cvd_tritan.png'))"
        ),
        new_markdown_cell(
            "### 5-Reader Comprehension Report (`partF_readers_report.md`)"
        ),
        new_code_cell(
            "with open('partF_readers_report.md', 'r', encoding='utf-8') as f:\n"
            "    display(Markdown(f.read()))"
        ),
    ]

    ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
    ep.preprocess(nb, {"metadata": {"path": HERE}})
    nb_path = os.path.join(HERE, "task5.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print(f"[+] task5.ipynb successfully executed: {nb_path}")


def main():
    create_and_execute_task1()
    create_and_execute_task2()
    create_and_execute_task3()
    create_and_execute_task4()
    create_and_execute_task5()
    print("=" * 80)
    print("All 5 Jupyter Notebooks generated and executed successfully!")
    print("=" * 80)

if __name__ == "__main__":
    main()

