<h1 align="center">Efficiency Analysis of Academic Institutions in Israel</h1>

<p align="center">
  Data Envelopment Analysis (DEA) of 7 universities and 9 colleges, 2014 to 2023
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-blue">
  <img alt="Method" src="https://img.shields.io/badge/method-DEA-green">
  <img alt="Period" src="https://img.shields.io/badge/period-2014--2023-lightgrey">
</p>

<p align="center">
  <img src="docs/images/efficiency_comparison.png" width="850" alt="Efficiency scores of universities, 2014 and 2021">
</p>

## Contents

- [About](#about)
- [Quick start](#quick-start)
- [What is computed](#what-is-computed)
- [Figures](#figures)
- [Method](#method)
- [Repository structure](#repository-structure)
- [Team](#team)

## About

This project measures how well Israeli academic institutions turn resources into results. Resources are expenses, staff and building area. Results are students, income, publications and citations.

The analysis follows the DG-DEA framework and has three parts:

| Part | Question |
|---|---|
| **Efficiency** | How well does an institution use its resources in a given year? |
| **Effectiveness** | How well do the outputs of one year (students, publications) lead to the outputs of a later year? |
| **Productivity ratios** | By what factor did students and publications change between two years? |

All results come from one dataset, `data/AcaDataSnowSet2025.xlsx`.

## Quick start

```
git clone https://github.com/Nathdo/DEA_Analysis.git
cd DEA_Analysis
pip install -r requirements.txt
cd analysis_v2
python run_analysis.py
python make_figures.py
```

| Command | Output |
|---|---|
| `python run_analysis.py` | `analysis_v2/results/dea_results.xlsx`: the three summary tables and the scores of each institution |
| `python make_figures.py` | `analysis_v2/results/figures/`: about 150 charts, grouped by type |

Python 3.10 or newer is recommended. The packages are listed in `requirements.txt` (pandas must be below version 3).

## What is computed

### Efficiency experiments

Each experiment is run for every year from 2014 to 2023, for universities, for colleges, and for both groups together.

| Experiment | Inputs | Outputs |
|---|---|---|
| Student Recruitment Efficiency | Marketing expenses, administrative staff | First-year students |
| Research Output Efficiency | Teaching and research expenses, senior staff | Citations |
| Operational Efficiency | Salary expenses, administrative staff | Income, students |
| Infrastructure Productivity | Administrative staff, gross area | Publications |

### Effectiveness and productivity ratios

Two time windows are used: **2014 to 2021** and **2016 to 2023**. Data for 2024 is not complete, so it is not used.

- **Effectiveness**: a DEA run where the students and publications of the start year are the inputs, and those of the end year are the outputs.
- **Productivity ratios**: end year divided by start year, for students and for publications.

## Figures

| Efficiency by institution | Efficiency over time |
|:---:|:---:|
| <img src="docs/images/efficiency_comparison.png" width="420"> | <img src="docs/images/efficiency_over_time.png" width="420"> |
| *Two years side by side* | *Scores from 2014 to 2023* |

| Peer weights (lambdas) | Productivity ratios |
|:---:|:---:|
| <img src="docs/images/peer_weights.png" width="420"> | <img src="docs/images/growth_ratios.png" width="420"> |
| *Which efficient institutions each one is compared with* | *Students, end year over start year* |

| Chart folder | Content |
|---|---|
| `efficiency_comparison/` | Two years side by side (2014 and 2021, 2016 and 2023) |
| `efficiency_by_year/` | One year, efficient institutions highlighted |
| `efficiency_over_time/` | Lines from 2014 to 2023 |
| `peer_weights/` | Lambda heatmaps for efficiency |
| `effectiveness/` | Scores and lambda heatmaps for the two windows |
| `growth_ratios/` | Student and publication ratios |
| `correlation/` | Correlation matrices of inputs and outputs |

All charts are stored in [`analysis_v2/results/figures`](analysis_v2/results/figures). The images on this page are copies kept in `docs/images/`.

## Method

- **Model**: input-oriented DEA, computed with the `dealib` package.
- **Returns to scale**: constant (CRS) for universities and colleges analysed separately, variable (VRS) for all institutions together.
- **Efficient**: a score of 1. A score below 1 is the share of inputs the institution would need if it matched its benchmarks.
- **Peer weights (lambdas)**: they show which efficient institutions an institution is compared with, and how much each one counts.

## Repository structure

```
DEA_Analysis/
├── data/                  Source dataset (AcaDataSnowSet2025.xlsx)
├── analysis_v2/           Updated analysis (run this one)
│   ├── run_analysis.py        Result tables
│   ├── make_figures.py        Charts
│   ├── dea_pipeline/          Data loading, DEA, summaries, plots
│   └── results/               dea_results.xlsx, updated Word tables, figures/
├── analysis_v1/           Original analysis (scripts, notebooks, stored results)
├── docs/                  Process diagram and README images
└── requirements.txt
```

Each analysis folder has its own README. `analysis_v2` recomputes everything from the dataset. The stored results of `analysis_v1` do not match a new run on the current data.

## Team

Shiri Ben Eliyahu, Yehonatan Levy, Nathan Douieb

Supervised by Dr. Gabriel David Pinto

## Future plans

- Open-source dashboard (AcaData.com)
- Anomaly detection and data tracking
- Collaboration with institutions abroad
