import numpy as np
import pandas as pd
from dealib import dea

from .data import paired_years


def efficiency_scores(
    panel: pd.DataFrame, experiments: dict, groups: dict, years
) -> pd.DataFrame:
    frames = []
    for experiment, (inputs, outputs) in experiments.items():
        for year in years:
            units = panel[panel["Year"] == year].dropna(subset=inputs + outputs)
            for group, (type_ids, returns_to_scale) in groups.items():
                members = units[units["Institution_TypeID"].isin(type_ids)]
                scores = _input_oriented(
                    members[inputs], members[outputs], returns_to_scale
                )
                frames.append(
                    pd.DataFrame(
                        {
                            "Experiment": experiment,
                            "Group": group,
                            "Year": year,
                            "Institution": members["Institution_Name"].to_numpy(),
                            "Score": scores,
                        }
                    )
                )
    return pd.concat(frames, ignore_index=True)


def effectiveness_scores(
    panel: pd.DataFrame, variables: list[str], groups: dict, windows: list
) -> pd.DataFrame:
    start_columns = [f"{name}_start" for name in variables]
    end_columns = [f"{name}_end" for name in variables]

    frames = []
    for start, end in windows:
        paired = paired_years(panel, start, end, variables)
        for group, (type_ids, returns_to_scale) in groups.items():
            members = paired[paired["Institution_TypeID"].isin(type_ids)]
            scores = _input_oriented(
                members[start_columns], members[end_columns], returns_to_scale
            )
            frames.append(
                pd.DataFrame(
                    {
                        "Window": window_label(start, end),
                        "Group": group,
                        "Institution": members["Institution_Name"].to_numpy(),
                        "Score": scores,
                    }
                )
            )
    return pd.concat(frames, ignore_index=True)


def growth_ratios(
    panel: pd.DataFrame, variables: list[str], windows: list
) -> pd.DataFrame:
    frames = []
    for start, end in windows:
        paired = paired_years(panel, start, end, variables)
        for name in variables:
            frames.append(
                pd.DataFrame(
                    {
                        "Measure": name,
                        "Window": window_label(start, end),
                        "Institution": paired["Institution_Name"].to_numpy(),
                        "Institution_TypeID": paired["Institution_TypeID"].to_numpy(),
                        "Ratio": (paired[f"{name}_end"] / paired[f"{name}_start"]).to_numpy(),
                    }
                )
            )
    return pd.concat(frames, ignore_index=True)


def window_label(start: int, end: int) -> str:
    return f"{start}–{end}"


def _input_oriented(
    inputs: pd.DataFrame, outputs: pd.DataFrame, returns_to_scale: str
) -> np.ndarray:
    model = dea(
        inputs.to_numpy(dtype=float),
        outputs.to_numpy(dtype=float),
        rts=returns_to_scale,
        orientation="input",
    )
    return np.asarray(model.eff, dtype=float)
