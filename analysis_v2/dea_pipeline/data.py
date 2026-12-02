from pathlib import Path

import pandas as pd

EXPENSE_CODES = {
    "Total_Expenses": 1,
    "Teaching_Research_Expenses": 2,
    "Salary_Expenses": 3,
    "Marketing_Expenses": 4,
    "Income": 5,
}
STAFF_CODES = {"Senior_Staff": 1, "Administrative_Staff": 4}
KEY_COLUMNS = ["Institution_Code", "Institution_Name", "Institution_TypeID"]


def load_panel(path: Path) -> pd.DataFrame:
    sheets = pd.read_excel(path, sheet_name=None)

    institutions = sheets["Dim_Institutions"].merge(
        sheets["Dim_Institutions_YearCode"], on="Institution_Code"
    )
    panel = institutions[["Institution_YearCode", *KEY_COLUMNS]].copy()
    panel["Institution_Name"] = (
        panel["Institution_Name"].str.replace('"', "", regex=False).str.split().str.join(" ")
    )

    academy = sheets["Fact_Academy"][
        [
            "Institution_YearCode",
            "Year",
            "Students",
            "First_Year_Students",
            "Number_of_Degree_Recipients",
        ]
    ].rename(columns={"Number_of_Degree_Recipients": "Degree_Recipients"})
    panel = panel.merge(academy, on="Institution_YearCode")

    panel = _add_values(
        panel, sheets["Expanses_Orederd1"], "Expanse_Code", "Amount", EXPENSE_CODES
    )
    panel = _add_values(
        panel, sheets["Staff_Oredered1"], "Staff_Type", "Staff_Amount", STAFF_CODES
    )

    openalex = sheets["OpenAlex_Data"][
        ["Institution_YearCode", "Publications Count", "Citations Count"]
    ].rename(
        columns={"Publications Count": "Publications", "Citations Count": "Citations"}
    )
    area = sheets["Gross_Area"].rename(columns={"Gross Area_2023": "Gross_Area"})

    panel = panel.merge(openalex, on="Institution_YearCode", how="left")
    return panel.merge(area, on="Institution_Code", how="left")


def paired_years(
    panel: pd.DataFrame, start: int, end: int, variables: list[str]
) -> pd.DataFrame:
    columns = KEY_COLUMNS + variables
    first = panel.loc[panel["Year"] == start, columns]
    last = panel.loc[panel["Year"] == end, columns]
    paired = first.merge(last, on=KEY_COLUMNS, suffixes=("_start", "_end"))
    return paired.dropna()


def _add_values(
    panel: pd.DataFrame,
    table: pd.DataFrame,
    code_column: str,
    value_column: str,
    codes: dict[str, int],
) -> pd.DataFrame:
    for name, code in codes.items():
        values = table.loc[
            table[code_column] == code, ["Institution_YearCode", value_column]
        ].rename(columns={value_column: name})
        panel = panel.merge(values, on="Institution_YearCode", how="left")
    return panel
