# Analysis v1 – original project

The first analysis, kept as it was written. The only change is the data path: every script reads `../data/AcaDataSnowSet2025.xlsx`. Run everything from this folder.

The pipeline is drawn in `../docs/DEA_Process_v1.drawio.pdf`.

## Efficiency

| Step | File | Role |
|---|---|---|
| 1 | `build.py` | Loads expenses and staff, bar plot helper |
| 2 | `experiments.py` | Inputs and outputs of the four experiments |
| 3 | `build_experiments.py` | Builds the experiment tables for each year |
| 4 | `dea_eff.py` | Runs DEA: CRS for universities and colleges, VRS for both together |
| 5 | `add_data.ipynb` | Collects all scores into `final_all_exp.xlsx` |
| 6 | `graphs.ipynb`, `plot.ipynb` | Charts |
| 7 | `statistics.ipynb` | Mean, standard deviation and share of efficient units, saved in `Statistics.xlsx` |

## Effectiveness

| File | Role |
|---|---|
| `effectiveness2.py` | Builds the dataset (students, income, publications) |
| `effectiveness.py` | DEA between a start year and an end year |
| `Effectiveness2.ipynb` | Runs and plots the effectiveness scores, saved in `Effectiveness.xlsx` |
| `Effectiveness_students_income.ipynb` | First version, based on students and income from 2014 to 2021 |

## Variable selection

`Correlation.ipynb` and `DEA_corr.ipynb` check the correlations between inputs and outputs.

## Note on the results

`final_all_exp.xlsx`, `Statistics.xlsx` and `Effectiveness.xlsx` are the stored results of the first project. Re-running the scripts on the current dataset gives different values, mainly for the research and operational experiments, and adds the missing 2023 data. The updated numbers are in `../analysis_v2`.
