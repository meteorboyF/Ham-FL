from __future__ import annotations


def fairness_corrected_weight(base_weight: float, recent_count: int, max_count: int) -> float:
    if base_weight < 0:
        raise ValueError("base_weight must be non-negative")
    if max_count <= 0:
        return base_weight
    correction = 1.0 - min(1.0, recent_count / (max_count + 1))
    return base_weight * correction
