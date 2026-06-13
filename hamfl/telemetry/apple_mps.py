from __future__ import annotations

from .schema import TelemetryPacket


class AppleMPSMonitor:
    def __init__(self, client_id: str) -> None:
        self.client_id = client_id

    def sample(self) -> TelemetryPacket:
        raise NotImplementedError(
            "Apple MPS telemetry should use torch.mps memory APIs and optional powermetrics/asitop. "
            "No fake MPS telemetry is emitted."
        )
