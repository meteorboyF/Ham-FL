from __future__ import annotations

import re


RAM_RE = re.compile(r"RAM\s+(\d+)/(\d+)MB")
TEMP_RE = re.compile(r"(?:GPU|CPU)@([0-9.]+)C")


def parse_tegrastats_line(line: str) -> dict[str, float | None]:
    ram = RAM_RE.search(line)
    temp = TEMP_RE.search(line)
    return {
        "memory_used_mb": float(ram.group(1)) if ram else None,
        "memory_total_mb": float(ram.group(2)) if ram else None,
        "temperature_c": float(temp.group(1)) if temp else None,
    }


class JetsonTegrastatsMonitor:
    def __init__(self, client_id: str) -> None:
        self.client_id = client_id

    def sample(self):
        raise NotImplementedError(
            "Jetson telemetry must be collected from tegrastats or jtop/jetson-stats on the device."
        )
