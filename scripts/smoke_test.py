from __future__ import annotations

import _bootstrap  # noqa: F401

from pathlib import Path

import numpy as np

from hamfl.aggregation.fedavg import weighted_average
from hamfl.aggregation.staleness import exponential_staleness_weight
from hamfl.config import load_config
from hamfl.logging.writers import CSVWriter, JSONLWriter
from hamfl.metrics.results import ResultRecord
from hamfl.schedulers.ema import EMACompletionTracker
from hamfl.schedulers.hamfl import HAMFLScheduler
from hamfl.telemetry.null import NullMonitor
from hamfl.utils.figures import save_placeholder_figure


def main() -> None:
    cfg = load_config("configs/default.yaml")
    monitor = NullMonitor("client_t1")
    telemetry = monitor.sample()
    ema = EMACompletionTracker(cfg.scheduler.ema_decay)
    ema.update("client_t1", 10.0)
    decision = HAMFLScheduler(cfg.scheduler).score("client_t1", 1.0, telemetry, ema.score("client_t1"))

    averaged = weighted_average([
        ([np.array([1.0, 2.0])], 0.5),
        ([np.array([3.0, 4.0])], 0.5),
    ])
    stale_weight = exponential_staleness_weight(0.5, 2, cfg.scheduler.staleness_lambda)

    output_dir = Path("results/smoke")
    jsonl = JSONLWriter(output_dir / "metrics.jsonl")
    csvw = CSVWriter(output_dir / "metrics.csv", ["run_id", "strategy", "round", "metric_name", "metric_value", "placeholder"])
    record = ResultRecord("smoke", "hamfl_smoke", 0, "placeholder_score", decision.score, True).to_dict()
    jsonl.write({**record, "staleness_weight": stale_weight, "avg_first": float(averaged[0][0])})
    csvw.write(record)
    save_placeholder_figure("paper/figures/smoke_placeholder.png", "Smoke Test Placeholder", "plot")
    print("Smoke test completed with fake data only. No experimental claim was produced.")


if __name__ == "__main__":
    main()
