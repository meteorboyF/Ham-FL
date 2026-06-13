from __future__ import annotations

import _bootstrap  # noqa: F401

from hamfl.utils.figures import save_placeholder_figure


FIGURES = [
    ("system_architecture.png", "HAM-FL System Architecture", "diagram"),
    ("scheduler_pipeline.png", "HAM-FL Scheduler Pipeline", "diagram"),
    ("device_topology.png", "Device Topology", "diagram"),
    ("experiment_workflow.png", "Experiment Workflow", "diagram"),
    ("time_to_accuracy.png", "Time-to-Accuracy Placeholder", "plot"),
    ("gpu_utilization.png", "GPU Utilization Placeholder", "plot"),
    ("staleness_distribution.png", "Staleness Distribution Placeholder", "plot"),
    ("ablation_results.png", "Ablation Results Placeholder", "plot"),
    ("per_client_fairness.png", "Per-Client Fairness Placeholder", "plot"),
]


def main() -> None:
    for filename, title, kind in FIGURES:
        path = save_placeholder_figure(f"paper/figures/{filename}", title, kind)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
