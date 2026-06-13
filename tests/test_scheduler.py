from hamfl.config import SchedulerConfig
from hamfl.schedulers.hamfl import HAMFLScheduler
from hamfl.telemetry.schema import TelemetryPacket


def test_scheduler_score_components():
    telemetry = TelemetryPacket("c1", 1.0, memory_total_mb=100, memory_used_mb=50, temperature_c=40)
    decision = HAMFLScheduler(SchedulerConfig()).score("c1", 1.0, telemetry, 1.0)
    assert 0 <= decision.score <= 1
    assert decision.components["memory_headroom"] == 0.5
    assert "batch_size" in decision.local_config
