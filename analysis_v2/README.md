# Analysis v2 – updated analysis

Recomputes the result tables of the paper (sections 4.1 to 4.3) from `../data/AcaDataSnowSet2025.xlsx`, for 2014 to 2023.

## Run

```
pip install -r ../requirements.txt
python run_analysis.py
```

Output: `results/dea_results.xlsx`, with the three summary tables and the detailed scores by institution.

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

## Code

| File | Role |
|---|---|
| `run_analysis.py` | Entry point |
| `dea_pipeline/config.py` | Experiments, groups, years and windows |
| `dea_pipeline/data.py` | Builds one institution-year table from the workbook |
| `dea_pipeline/dea.py` | DEA runs and growth ratios |
| `dea_pipeline/summary.py` | Summary statistics |
