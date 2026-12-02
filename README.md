# DEA – Efficiency Analysis of Academic Institutions in Israel

This project evaluates the efficiency of academic institutions in Israel using **Data Envelopment Analysis (DEA)**. Seven universities and nine engineering colleges are compared on how effectively they turn resources (expenses, staff, infrastructure) into outcomes (students, income, publications, citations).

![DEA matrix](docs/images/matrix.png)

## Objectives

- Measure efficiency with DEA under constant (CRS) and variable (VRS) returns to scale
- Follow institutional performance from 2014 to 2023
- Measure long-term effectiveness by comparing outputs between two years (2014 to 2021, 2016 to 2023)
- Identify institutions with high or low efficiency to support decision-making

## Repository structure

| Folder | Content |
|---|---|
| `data/` | `AcaDataSnowSet2025.xlsx`, the single source dataset (fact and dimension tables) |
| `analysis_v1/` | Original analysis: scripts, notebooks and results of the first project. See its README |
| `analysis_v2/` | Updated analysis: one script recomputes all result tables from `data/`. See its README |
| `docs/` | Process diagram of the original pipeline and figures |

`analysis_v2` replaces the stored results of `analysis_v1` (`final_all_exp.xlsx`), which do not match a re-run on the current dataset.

## Getting started

```
pip install -r requirements.txt
cd analysis_v2
python run_analysis.py
```

The results are written to `analysis_v2/results/dea_results.xlsx`.

## Methodology

- **Method**: input-oriented DEA (`dealib`)
- **Models**: CRS for universities and colleges analysed separately, VRS for all institutions together
- **Inputs**: marketing, salary and teaching and research expenses, senior and administrative staff, gross area
- **Outputs**: students, first-year students, income, publications, citations

![Lambdas](docs/images/lambdas.png)

## Team

- Shiri Ben Eliyahu
- Yehonatan Levy
- Nathan Douieb

**Supervised by**: Dr. Gabriel David Pinto

## Future plans

- Build an open-source dashboard (AcaData.com)
- Integrate anomaly detection and data tracking
- Collaborate with institutions internationally
