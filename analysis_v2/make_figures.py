import argparse
import re
from pathlib import Path

from dea_pipeline import config, plots
from dea_pipeline.data import load_panel
from dea_pipeline.dea import (
    effectiveness_peers,
    effectiveness_scores,
    efficiency_peers,
    efficiency_scores,
    growth_ratios,
)

HERE = Path(__file__).resolve().parent
DEFAULT_DATA = HERE.parent / "data" / "AcaDataSnowSet2025.xlsx"
DEFAULT_OUTPUT = HERE / "results" / "figures"


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def efficiency_figures(panel, output: Path) -> None:
    window_years = sorted({year for window in config.EFFECTIVENESS_WINDOWS for year in window})
    scores = efficiency_scores(
        panel, config.EXPERIMENTS, config.GROUPS, config.EFFICIENCY_YEARS
    )
    evolutions = {
        key: table.pivot(index="Year", columns="Institution", values="Score")
        for key, table in scores.groupby(["Experiment", "Group"], sort=False)
    }

    for (experiment, group), evolution in evolutions.items():
        name = f"{slug(experiment)}_{slug(group)}"
        title = f"{experiment} – {group}"
        plots.evolution_lines(
            evolution, title, output / "efficiency_over_time" / f"{name}.png"
        )
        for start, end in config.EFFECTIVENESS_WINDOWS:
            plots.comparison_bars(
                evolution.loc[start],
                evolution.loc[end],
                (str(start), str(end)),
                f"{title}: {start} vs {end}",
                output / "efficiency_comparison" / f"{name}_{start}_{end}.png",
            )
        for year in window_years:
            plots.efficiency_bars(
                evolution.loc[year],
                f"{title} ({year})",
                output / "efficiency_by_year" / f"{name}_{year}.png",
            )

    peers = efficiency_peers(panel, config.EXPERIMENTS, config.GROUPS, window_years)
    for (experiment, group, year), weights in peers.items():
        plots.peer_heatmap(
            weights,
            f"Peer weights: {experiment} – {group} ({year})",
            output / "peer_weights" / f"{slug(experiment)}_{slug(group)}_{year}.png",
        )


def effectiveness_figures(panel, output: Path) -> None:
    scores = effectiveness_scores(
        panel, config.EFFECTIVENESS_VARIABLES, config.GROUPS, config.EFFECTIVENESS_WINDOWS
    )
    for (window, group), table in scores.groupby(["Window", "Group"], sort=False):
        plots.efficiency_bars(
            table.set_index("Institution")["Score"],
            f"Effectiveness – {group} ({window})",
            output / "effectiveness" / f"scores_{slug(group)}_{slug(window)}.png",
            metric="Effectiveness score",
        )

    peers = effectiveness_peers(
        panel, config.EFFECTIVENESS_VARIABLES, config.GROUPS, config.EFFECTIVENESS_WINDOWS
    )
    for (window, group), weights in peers.items():
        plots.peer_heatmap(
            weights,
            f"Peer weights: effectiveness – {group} ({window})",
            output / "effectiveness" / f"peer_weights_{slug(group)}_{slug(window)}.png",
        )


def ratio_figures(panel, output: Path) -> None:
    ratios = growth_ratios(panel, config.GROWTH_VARIABLES, config.EFFECTIVENESS_WINDOWS)
    for measure, table in ratios.groupby("Measure", sort=False):
        plots.ratio_bars(
            table,
            f"{measure.replace('_', ' ')} ratio by institution",
            output / "growth_ratios" / f"{slug(measure)}_ratio.png",
        )


def correlation_figures(panel, output: Path) -> None:
    observed = panel[panel["Year"].isin(list(config.EFFICIENCY_YEARS))]
    variables = {
        "inputs": config.CORRELATION_INPUTS,
        "outputs": config.CORRELATION_OUTPUTS,
    }
    for group, (type_ids, _) in config.GROUPS.items():
        members = observed[observed["Institution_TypeID"].isin(type_ids)]
        for kind, columns in variables.items():
            plots.correlation_heatmap(
                members[columns].corr(),
                f"{kind.capitalize()} correlation – {group}",
                output / "correlation" / f"{kind}_{slug(group)}.png",
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate the figures of the DEA analysis.")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    panel = load_panel(args.data)
    efficiency_figures(panel, args.output)
    effectiveness_figures(panel, args.output)
    ratio_figures(panel, args.output)
    correlation_figures(panel, args.output)

    print(f"Figures written to {args.output}")


if __name__ == "__main__":
    main()
