# Analysis v2 – updated analysis

Recomputes the result tables of the paper (sections 4.1 to 4.3) from `../data/AcaDataSnowSet2025.xlsx`, for 2014 to 2023.

## Run

```
pip install -r ../requirements.txt
python run_analysis.py
```

Output: `results/dea_results.xlsx`, with the three summary tables and the detailed scores by institution. `results/Analysis_table_updated.docx` holds the same tables in the Word format of the paper.

## What is computed

| Table | Content |
|---|---|
| 4.1 Efficiency | Four experiments, each year from 2014 to 2023, for universities (CRS), colleges (CRS) and both together (VRS) |
| 4.2 Effectiveness | DEA with students and publications of the start year as inputs and of the end year as outputs, for 2014 to 2021 and 2016 to 2023 |
| 4.3 Growth ratios | End year divided by start year, for students and publications, same two windows |

| Experiment | Inputs | Outputs |
|---|---|---|
| Student Recruitment Efficiency | Marketing expenses, administrative staff | First-year students |
| Research Output Efficiency | Teaching and research expenses, senior staff | Citations |
| Operational Efficiency | Salary expenses, administrative staff | Income, students |
| Infrastructure Productivity | Administrative staff, gross area | Publications |

An institution is efficient when its score is 1.

## Figures

```
python make_figures.py
```

The PNG files are written to `results/figures/` and are stored in Git.

| Folder | Content |
|---|---|
| `efficiency_over_time/` | Score of each institution from 2014 to 2023, one line per institution |
| `efficiency_comparison/` | Grouped bars, start year against end year of each window |
| `efficiency_by_year/` | Bars for a single year, reference institutions (score 1) in dark blue |
| `peer_weights/` | Benchmark weights (lambdas): which institutions each one is compared with |
| `effectiveness/` | Effectiveness scores and benchmark weights for each window |
| `growth_ratios/` | Student and publication ratios by institution |
| `correlation/` | Correlation of inputs and of outputs, for each group |

Benchmark weights that sum to more than 1 are rescaled to sum to 1, as in `analysis_v1`. Weights below 0.005 are not shown.

## Code

| File | Role |
|---|---|
| `run_analysis.py` | Computes the tables and writes the Excel file |
| `make_figures.py` | Generates all figures |
| `dea_pipeline/config.py` | Experiments, groups, years and windows |
| `dea_pipeline/data.py` | Builds one institution-year table from the workbook |
| `dea_pipeline/dea.py` | DEA runs and growth ratios |
| `dea_pipeline/summary.py` | Summary statistics |
| `dea_pipeline/plots.py` | Chart functions |
