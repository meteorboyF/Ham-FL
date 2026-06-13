from __future__ import annotations

from dataclasses import dataclass

from hamfl.config import SchedulerConfig
from hamfl.telemetry.schema import TelemetryPacket


@dataclass(frozen=True)
class SchedulerDecision:
    client_id: str
    score: float
    components: dict[str, float]
    local_config: dict[str, int | float]


def local_config_from_score(score: float) -> dict[str, int | float]:
    clipped = max(0.0, min(1.0, score))
    if clipped >= 0.75:
        return {"local_epochs": 3, "batch_size": 32, "image_size": 224}
    if clipped >= 0.45:
        return {"local_epochs": 2, "batch_size": 16, "image_size": 192}
    return {"local_epochs": 1, "batch_size": 8, "image_size": 160}


class HAMFLScheduler:
    def __init__(self, config: SchedulerConfig) -> None:
        self.config = config

    def score(
        self,
        client_id: str,
        static_capability_score: float,
        telemetry: TelemetryPacket,
        ema_completion_score: float,
        fairness_score: float = 1.0,
    ) -> SchedulerDecision:
        telemetry.validate()
        components = {
            "static_capability": max(0.0, min(1.0, static_capability_score)),
            "memory_headroom": telemetry.memory_headroom_score,
            "thermal_headroom": telemetry.thermal_headroom_score,
            "ema_completion": max(0.0, min(1.0, ema_completion_score)),
            "fairness": max(0.0, min(1.0, fairness_score)),
        }
        lbs = (
            self.config.alpha * components["static_capability"]
            + self.config.beta * components["memory_headroom"]
            + self.config.gamma * components["thermal_headroom"]
            + self.config.delta * components["ema_completion"]
            + self.config.fairness_weight * components["fairness"]
        )
        normalizer = self.config.alpha + self.config.beta + self.config.gamma + self.config.delta + self.config.fairness_weight
        score = lbs / normalizer if normalizer else 0.0
        return SchedulerDecision(
            client_id=client_id,
            score=score,
            components=components,
            local_config=local_config_from_score(score),
        )
