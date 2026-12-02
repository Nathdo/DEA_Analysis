import numpy as np
import pandas as pd
from dealib import dea

from .data import paired_years


def efficiency_scores(
    panel: pd.DataFrame, experiments: dict, groups: dict, years
) -> pd.DataFrame:
    frames = []
    for experiment, group, year, names, model in _efficiency_runs(
        panel, experiments, groups, years
    ):
        frames.append(
            pd.DataFrame(
                {
                    "Experiment": experiment,
                    "Group": group,
                    "Year": year,
                    "Institution": names,
                    "Score": np.asarray(model.eff, dtype=float),
                }
            )
        )
    return pd.concat(frames, ignore_index=True)


def efficiency_peers(
    panel: pd.DataFrame, experiments: dict, groups: dict, years
) -> dict[tuple, pd.DataFrame]:
    return {
        (experiment, group, year): _peer_weights(model, names)
        for experiment, group, year, names, model in _efficiency_runs(
            panel, experiments, groups, years
        )
    }


def effectiveness_scores(
    panel: pd.DataFrame, variables: list[str], groups: dict, windows: list
) -> pd.DataFrame:
    frames = []
    for window, group, names, model in _effectiveness_runs(
        panel, variables, groups, windows
    ):
        frames.append(
            pd.DataFrame(
                {
                    "Window": window,
                    "Group": group,
                    "Institution": names,
                    "Score": np.asarray(model.eff, dtype=float),
                }
            )
        )
    return pd.concat(frames, ignore_index=True)


def effectiveness_peers(
    panel: pd.DataFrame, variables: list[str], groups: dict, windows: list
) -> dict[tuple, pd.DataFrame]:
    return {
        (window, group): _peer_weights(model, names)
        for window, group, names, model in _effectiveness_runs(
            panel, variables, groups, windows
        )
    }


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


def _efficiency_runs(panel, experiments, groups, years):
    for experiment, (inputs, outputs) in experiments.items():
        for year in years:
            units = panel[panel["Year"] == year].dropna(subset=inputs + outputs)
            for group, (type_ids, returns_to_scale) in groups.items():
                members = units[units["Institution_TypeID"].isin(type_ids)]
                model = _solve(members[inputs], members[outputs], returns_to_scale)
                yield experiment, group, year, members["Institution_Name"].to_numpy(), model


def _effectiveness_runs(panel, variables, groups, windows):
    start_columns = [f"{name}_start" for name in variables]
    end_columns = [f"{name}_end" for name in variables]
    for start, end in windows:
        paired = paired_years(panel, start, end, variables)
        for group, (type_ids, returns_to_scale) in groups.items():
            members = paired[paired["Institution_TypeID"].isin(type_ids)]
            model = _solve(members[start_columns], members[end_columns], returns_to_scale)
            yield window_label(start, end), group, members["Institution_Name"].to_numpy(), model


def _solve(inputs: pd.DataFrame, outputs: pd.DataFrame, returns_to_scale: str):
    return dea(
        inputs.to_numpy(dtype=float),
        outputs.to_numpy(dtype=float),
        rts=returns_to_scale,
        orientation="input",
    )


def _peer_weights(model, names: np.ndarray) -> pd.DataFrame:
    weights = np.asarray(model.lambdas, dtype=float)
    totals = weights.sum(axis=1, keepdims=True)
    weights = np.where(totals > 1, weights / totals, weights)
    return pd.DataFrame(weights, index=names, columns=names)
