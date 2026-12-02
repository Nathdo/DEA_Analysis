import pandas as pd

from .config import TOLERANCE


def efficiency_summary(scores: pd.DataFrame) -> pd.DataFrame:
    return _describe(scores, ["Experiment", "Group"])


def effectiveness_summary(scores: pd.DataFrame) -> pd.DataFrame:
    return _describe(scores, ["Window", "Group"])


def ratio_summary(ratios: pd.DataFrame, groups: dict) -> pd.DataFrame:
    rows = []
    for group, (type_ids, _) in groups.items():
        members = ratios[ratios["Institution_TypeID"].isin(type_ids)]
        for (measure, window), values in members.groupby(
            ["Measure", "Window"], sort=False
        )["Ratio"]:
            rows.append(
                {
                    "Measure": measure,
                    "Window": window,
                    "Group": group,
                    "Mean": values.mean(),
                    "Std": values.std(),
                    "Above mean (%)": 100 * (values > values.mean()).mean(),
                }
            )
    return pd.DataFrame(rows)


def _describe(scores: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    summary = scores.groupby(by, sort=False)["Score"].agg(
        Mean="mean",
        Std="std",
        Min="min",
        Max="max",
        Efficient=lambda s: 100 * (s >= 1 - TOLERANCE).mean(),
    )
    return summary.rename(columns={"Efficient": "Efficient (%)"}).reset_index()
