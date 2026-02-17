# Local CSV Explore Template

This repo is a lightweight, reproducible workflow for exploring filtered warehouse exports locally.

It replaces:

    SQL → Sheets → manual pivots → brittle charts

With:

    Export CSV → Run notebook → Explore → Lock charts → Screenshot

No BI tool. No server. Fully local. Fully reproducible.

---

## ONE-TIME SETUP

1. Install Miniconda (if not already installed)

Download and install from:
https://docs.conda.io/en/latest/miniconda.html

2. Create the Python environment

Open Terminal and run:

    conda create -n explore python=3.11 -y
    conda activate explore

If activation fails, run:

    conda init

Then close Terminal completely, reopen it, and run:

    conda activate explore

3. Install required packages

With the (explore) environment active, run:

    pip install jupyterlab pandas plotly ipywidgets ipykernel
    python -m ipykernel install --user --name explore --display-name "Python (explore)"

Setup is now complete.

---

## WEEKLY WORKFLOW (NORMAL USAGE)

Each week:

1. Activate the environment and enter the repo

Open Terminal and run:

    conda activate explore
    cd path/to/this/repo

2. Open the notebook

Option A (Recommended): Cursor

    cursor .

Create a new analysis folder (recommended):

    python scripts/new_csv_analysis.py <name>

This creates:

    analyses/YYYY-MM-<name>/
        explore.ipynb
        data.csv

Commit `analyses/` folders if you want full reproducibility (notebook + CSV). If your CSVs are huge or sensitive, consider keeping the notebook committed but storing the CSV elsewhere (or using Git LFS / a private repo).

Then open:

    analyses/YYYY-MM-<name>/explore.ipynb

In the top-right kernel selector, choose:

    Python (explore)

Option B: Jupyter Lab

    jupyter lab

Then open:

    analyses/YYYY-MM-<name>/explore.ipynb

in the browser.

3. Restart the kernel

Before running anything, click:

    Restart

This ensures a clean state.

4. Run all cells

Click:

    Run All

The notebook will:

- Load data.csv (from the analysis folder)
- Enable interactive explorer panels
- Regenerate all locked charts

---

## UPDATING THE DATA (WEEKLY REFRESH)

1. Replace the CSV file

Overwrite:

    analyses/YYYY-MM-<name>/data.csv

Requirements:

- Column names must stay the same
- The date column must stay the same
- The date column must still parse correctly

2. Restart kernel

Click:

    Restart

3. Click Run All

All explorer panels and locked charts regenerate automatically.

No re-fiddling required for locked charts.

---

## EXPLORE → LOCK WORKFLOW

The notebook separates:

    Exploration (temporary)
    Reproducible charts (permanent)

---

## Explorer Mode (Interactive)

To create an interactive explorer panel, run:

    create_explorer(df, DATE_COLUMN)

You can:

- Change grouping column
- Switch chart type (stacked bar / line / pie)
- Change time bucket (D / W / M)
- Explore freely

Each call to create_explorer(...) creates an independent interactive chart panel.

---

## Locking a Chart (Reproducible)

When a chart looks good, the explorer prints a line like:

    locked_chart("warehouse", chart="stacked_bar", freq="W", df=df, date_col=DATE_COLUMN)

Copy that line.

Paste it into a new cell under the "Locked Charts" section.

Example locked section:

    locked_chart("warehouse", chart="stacked_bar", freq="W", df=df, date_col=DATE_COLUMN)
    locked_chart("error_category", chart="stacked_bar", freq="W", df=df, date_col=DATE_COLUMN)
    locked_chart("warehouse", chart="pie", freq="D", df=df, date_col=DATE_COLUMN)

Locked charts:

- Regenerate on every Run All
- Never require re-fiddling
- Are fully reproducible

---

## RECOMMENDED NOTEBOOK STRUCTURE

1. Imports
2. Load Data
3. Explorer + Locked Chart Definitions
4. Explorer Panels (temporary)
5. Locked Charts (reproducible section)

Keep locked charts at the bottom.

---

## TROUBLESHOOTING

If the kernel does not appear in Cursor:

    python -m ipykernel install --user --name explore --display-name "Python (explore)"

Then reload Cursor.

If charts do not render:

- Restart kernel
- Click Run All

If CSV changes break charts:

- Confirm DATE_COLUMN still exists
- Confirm column names match locked charts
- Confirm the date column parses to datetime

---

## DESIGN PHILOSOPHY

- Explorers are temporary.
- Locked charts are explicit.
- No hidden state.
- No persistence magic.
- Everything is code.
- Weekly workflow is deterministic.

Goal:

    Export → Run All → Explore → Lock → Screenshot

Minimal friction. Fully local. Fully reproducible.
