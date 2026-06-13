from __future__ import annotations


def fairness_score(client_id: str, contribution_counts: dict[str, int]) -> float:
    if not contribution_counts:
        return 1.0
    max_count = max(contribution_counts.values()) or 1
    count = contribution_counts.get(client_id, 0)
    return max(0.0, min(1.0, 1.0 - (count / (max_count + 1))))
