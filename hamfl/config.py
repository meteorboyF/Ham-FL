from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class SchedulerConfig:
    alpha: float = 0.30
    beta: float = 0.20
    gamma: float = 0.20
    delta: float = 0.30
    fairness_weight: float = 0.0
    staleness_lambda: float = 0.10
    ema_decay: float = 0.80


@dataclass(frozen=True)
class AppConfig:
    raw: dict[str, Any]
    scheduler: SchedulerConfig


def load_config(path: str | Path) -> AppConfig:
    path = Path(path)
    with path.open("r", encoding="utf-8") as handle:
        raw = yaml.safe_load(handle) or {}
    scheduler = SchedulerConfig(**(raw.get("scheduler") or {}))
    return AppConfig(raw=raw, scheduler=scheduler)
