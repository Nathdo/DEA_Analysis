import argparse
from pathlib import Path

import pandas as pd

from dea_analysis import config
from dea_analysis.data import load_panel
from dea_analysis.dea import effectiveness_scores, efficiency_scores, growth_ratios
from dea_analysis.summary import (
    effectiveness_summary,
    efficiency_summary,
    ratio_summary,
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="DEA efficiency, effectiveness and growth ratios for Israeli institutions."
    )
    parser.add_argument("--data", type=Path, default=Path("data/AcaDataSnowSet2025.xlsx"))
    parser.add_argument("--output", type=Path, default=Path("results/dea_results.xlsx"))
    args = parser.parse_args()

    panel = load_panel(args.data)

    efficiency = efficiency_scores(
        panel, config.EXPERIMENTS, config.GROUPS, config.EFFICIENCY_YEARS
    )
    effectiveness = effectiveness_scores(
        panel, config.EFFECTIVENESS_VARIABLES, config.GROUPS, config.EFFECTIVENESS_WINDOWS
    )
    ratios = growth_ratios(panel, config.GROWTH_VARIABLES, config.EFFECTIVENESS_WINDOWS)

    sheets = {
        "4.1 Efficiency": efficiency_summary(efficiency),
        "4.2 Effectiveness": effectiveness_summary(effectiveness),
        "4.3 Growth ratios": ratio_summary(ratios, config.GROUPS),
        "Efficiency scores": efficiency,
        "Effectiveness scores": effectiveness,
        "Growth ratios": ratios.drop(columns="Institution_TypeID"),
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(args.output) as writer:
        for name, table in sheets.items():
            table.round(3).to_excel(writer, sheet_name=name, index=False)

    print(f"Results written to {args.output}")


if __name__ == "__main__":
    main()
