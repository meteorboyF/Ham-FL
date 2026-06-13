from __future__ import annotations


class EMACompletionTracker:
    def __init__(self, decay: float = 0.8) -> None:
        if not 0.0 <= decay < 1.0:
            raise ValueError("decay must be in [0, 1)")
        self.decay = decay
        self.values: dict[str, float] = {}

    def update(self, client_id: str, completion_seconds: float) -> float:
        if completion_seconds <= 0:
            raise ValueError("completion_seconds must be positive")
        previous = self.values.get(client_id, completion_seconds)
        current = self.decay * previous + (1.0 - self.decay) * completion_seconds
        self.values[client_id] = current
        return current

    def score(self, client_id: str) -> float:
        if client_id not in self.values:
            return 1.0
        fastest = min(self.values.values())
        return max(0.0, min(1.0, fastest / self.values[client_id]))
