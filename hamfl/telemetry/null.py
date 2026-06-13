from __future__ import annotations

from time import time

from .schema import TelemetryPacket


class NullMonitor:
    """Deterministic monitor for tests and smoke runs."""

    def __init__(self, client_id: str = "null_client") -> None:
        self.client_id = client_id

    def sample(self) -> TelemetryPacket:
        packet = TelemetryPacket(
            client_id=self.client_id,
            timestamp=time(),
            memory_total_mb=1000.0,
            memory_used_mb=250.0,
            gpu_utilization=0.0,
            temperature_c=45.0,
            power_w=0.0,
        )
        packet.validate()
        return packet
