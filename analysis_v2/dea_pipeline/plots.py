from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.patches import Patch

from .config import TOLERANCE

REFERENCE_COLOR = "royalblue"
BENCHMARKED_COLOR = "skyblue"
MIN_WEIGHT = 0.005
START_COLOR = "forestgreen"
END_COLOR = "royalblue"

sns.set_theme(style="whitegrid")


def efficiency_bars(
    scores: pd.Series, title: str, path: Path, metric: str = "Efficiency score"
) -> None:
    ordered = scores.sort_values()
    colors = [
        REFERENCE_COLOR if score >= 1 - TOLERANCE else BENCHMARKED_COLOR
        for score in ordered
    ]
    fig, ax = plt.subplots(figsize=(12, 0.45 * len(ordered) + 2))
    bars = ax.barh(ordered.index, ordered.to_numpy(), color=colors)
    ax.bar_label(bars, fmt="%.2f", padding=3)
    ax.set_xlim(0, 1.1)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(metric)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.legend(
        handles=[
            Patch(color=REFERENCE_COLOR, label="Reference"),
            Patch(color=BENCHMARKED_COLOR, label="Benchmarked"),
        ],
        loc="lower right",
    )
    _save(fig, path)


def comparison_bars(
    start: pd.Series, end: pd.Series, labels: tuple[str, str], title: str, path: Path
) -> None:
    frame = pd.DataFrame({labels[0]: start, labels[1]: end})
    fig, ax = plt.subplots(figsize=(max(10, 0.9 * len(frame) + 4), 6))
    frame.plot.bar(ax=ax, color=[START_COLOR, END_COLOR], width=0.75)
    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f", fontsize=8, padding=2)
    ax.set_ylim(0, 1.2)
    ax.grid(axis="x", visible=False)
    ax.set_ylabel("Efficiency score")
    ax.set_xlabel("")
    ax.set_title(title, fontsize=14, fontweight="bold")
    rotation = 45 if len(frame) > 8 else 0
    plt.setp(ax.get_xticklabels(), rotation=rotation, ha="right" if rotation else "center")
    ax.legend(loc="upper right", ncol=2)
    _save(fig, path)


def evolution_lines(scores: pd.DataFrame, title: str, path: Path) -> None:
    palette = sns.color_palette("tab20", n_colors=scores.shape[1])
    fig, ax = plt.subplots(figsize=(14, 6))
    for color, institution in zip(palette, scores.columns):
        ax.plot(
            scores.index, scores[institution], marker="o", color=color, label=institution
        )
    ax.set_xticks(scores.index)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("Year")
    ax.set_ylabel("Efficiency score")
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.legend(title="Institution", bbox_to_anchor=(1.02, 1), loc="upper left")
    _save(fig, path)


def peer_heatmap(weights: pd.DataFrame, title: str, path: Path) -> None:
    visible = weights.where(weights >= MIN_WEIGHT, 0)
    peers = visible.loc[:, (visible > 0).any(axis=0)]
    values = peers.to_numpy()
    labels = np.where(values > 0, np.char.mod("%.2f", values), "")
    width = max(1.2 * peers.shape[1] + 4, 0.16 * len(title) + 2)
    fig, ax = plt.subplots(figsize=(width, 0.5 * peers.shape[0] + 2))
    sns.heatmap(
        peers,
        annot=labels,
        fmt="",
        cmap="Blues",
        vmin=0,
        vmax=1,
        cbar=False,
        linewidths=0.5,
        linecolor="white",
        ax=ax,
    )
    ax.set_xlabel("Benchmark institution")
    ax.set_ylabel("Evaluated institution")
    ax.set_title(title, fontsize=14, fontweight="bold")
    _save(fig, path)


def ratio_bars(ratios: pd.DataFrame, title: str, path: Path) -> None:
    ordered = ratios.sort_values(["Institution_TypeID", "Institution"])
    fig, ax = plt.subplots(figsize=(14, 6))
    sns.barplot(
        data=ordered,
        x="Institution",
        y="Ratio",
        hue="Window",
        palette=[START_COLOR, END_COLOR],
        ax=ax,
    )
    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f", fontsize=8, padding=2)
    ax.axhline(1, color="grey", linestyle="--", linewidth=1)
    ax.grid(axis="x", visible=False)
    ax.margins(y=0.1)
    ax.set_xlabel("")
    ax.set_ylabel("End year / start year")
    ax.set_title(title, fontsize=14, fontweight="bold")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    ax.legend(title="Window")
    _save(fig, path)


def correlation_heatmap(correlation: pd.DataFrame, title: str, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(0.9 * len(correlation) + 5, 0.6 * len(correlation) + 3))
    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        vmin=min(0, correlation.to_numpy().min()),
        vmax=1,
        cbar=False,
        ax=ax,
    )
    ax.set_title(title, fontsize=14, fontweight="bold")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    _save(fig, path)


def _save(fig, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
