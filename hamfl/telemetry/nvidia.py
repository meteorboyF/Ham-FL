from __future__ import annotations

from .schema import TelemetryPacket


class NvidiaNVMLMonitor:
    def __init__(self, client_id: str, device_index: int = 0) -> None:
        self.client_id = client_id
        self.device_index = device_index

    def sample(self) -> TelemetryPacket:
        raise NotImplementedError(
            "NVIDIA telemetry requires pynvml/nvidia-ml-py integration on a CUDA host. "
            "This skeleton intentionally avoids fake GPU telemetry."
        )
