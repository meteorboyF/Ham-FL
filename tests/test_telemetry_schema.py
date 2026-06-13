import pytest

from hamfl.telemetry.null import NullMonitor
from hamfl.telemetry.schema import TelemetryPacket


def test_telemetry_packet_validation():
    packet = TelemetryPacket("c1", 1.0, memory_total_mb=100, memory_used_mb=10, gpu_utilization=0.5)
    packet.validate()
    assert packet.memory_headroom_score == 0.9


def test_telemetry_packet_rejects_invalid_utilization():
    with pytest.raises(ValueError):
        TelemetryPacket("c1", 1.0, gpu_utilization=2.0).validate()


def test_null_monitor():
    packet = NullMonitor("c1").sample()
    assert packet.client_id == "c1"
    assert packet.memory_headroom_score > 0
