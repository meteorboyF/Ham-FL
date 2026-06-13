from __future__ import annotations

from math import exp


def exponential_staleness_weight(data_fraction: float, staleness: int | float, lambda_: float) -> float:
    if data_fraction < 0:
        raise ValueError("data_fraction must be non-negative")
    if staleness < 0:
        raise ValueError("staleness must be non-negative")
    if lambda_ < 0:
        raise ValueError("lambda_ must be non-negative")
    return data_fraction * exp(-lambda_ * staleness)
