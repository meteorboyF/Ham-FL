from __future__ import annotations

import numpy as np


def weighted_average(updates: list[tuple[list[np.ndarray], float]]) -> list[np.ndarray]:
    if not updates:
        raise ValueError("updates cannot be empty")
    total = sum(weight for _, weight in updates)
    if total <= 0:
        raise ValueError("sum of weights must be positive")
    result = [np.zeros_like(array, dtype=float) for array in updates[0][0]]
    for arrays, weight in updates:
        for idx, array in enumerate(arrays):
            result[idx] += array * (weight / total)
    return result
