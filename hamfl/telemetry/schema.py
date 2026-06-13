from __future__ import annotations

from dataclasses import dataclass, asdict
from time import time


@dataclass(frozen=True)
class TelemetryPacket:
    client_id: str
    timestamp: float
    memory_total_mb: float | None = None
    memory_used_mb: float | None = None
    gpu_utilization: float | None = None
    temperature_c: float | None = None
    power_w: float | None = None

    def validate(self) -> None:
        if not self.client_id:
            raise ValueError("TelemetryPacket.client_id is required")
        for name in ("gpu_utilization",):
            value = getattr(self, name)
            if value is not None and not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be in [0, 1]")
        if self.memory_total_mb is not None and self.memory_total_mb < 0:
            raise ValueError("memory_total_mb must be non-negative")
        if self.memory_used_mb is not None and self.memory_used_mb < 0:
            raise ValueError("memory_used_mb must be non-negative")
        if (
            self.memory_total_mb is not None
            and self.memory_used_mb is not None
            and self.memory_used_mb > self.memory_total_mb
        ):
            raise ValueError("memory_used_mb cannot exceed memory_total_mb")

    @property
    def memory_headroom_score(self) -> float:
        if not self.memory_total_mb:
            return 1.0
        used = self.memory_used_mb or 0.0
        return max(0.0, min(1.0, 1.0 - used / self.memory_total_mb))

    @property
    def thermal_headroom_score(self) -> float:
        if self.temperature_c is None:
            return 1.0
        return max(0.0, min(1.0, (90.0 - self.temperature_c) / 50.0))

    def to_dict(self) -> dict:
        return asdict(self)


def packet_now(client_id: str) -> TelemetryPacket:
    packet = TelemetryPacket(client_id=client_id, timestamp=time())
    packet.validate()
    return packet
