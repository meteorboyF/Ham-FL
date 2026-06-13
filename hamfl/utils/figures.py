from __future__ import annotations

import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", str(Path(".matplotlib-cache").resolve()))

import matplotlib.pyplot as plt


def save_placeholder_figure(path: str | Path, title: str, kind: str = "diagram") -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.set_title(title)
    ax.text(0.5, 0.55, "PLACEHOLDER", ha="center", va="center", fontsize=24, weight="bold")
    ax.text(0.5, 0.42, "TO BE REPLACED AFTER EXPERIMENTS", ha="center", va="center", fontsize=11)
    if kind == "plot":
        ax.plot([0, 1, 2], [0, 0, 0], linestyle="--", color="gray")
        ax.set_xlabel("TODO")
        ax.set_ylabel("TODO")
    else:
        ax.axis("off")
    fig.subplots_adjust(left=0.12, right=0.95, top=0.86, bottom=0.16)
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path
