from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class ResultRecord:
    run_id: str
    strategy: str
    round: int
    metric_name: str
    metric_value: float | None
    placeholder: bool = True

    def validate(self) -> None:
        if not self.run_id:
            raise ValueError("run_id is required")
        if not self.strategy:
            raise ValueError("strategy is required")
        if self.round < 0:
            raise ValueError("round must be non-negative")
        if not self.metric_name:
            raise ValueError("metric_name is required")

    def to_dict(self) -> dict:
        self.validate()
        return asdict(self)
