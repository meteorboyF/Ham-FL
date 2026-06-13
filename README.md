# HAM-FL

Research codebase for **HAM-FL: Hardware-Aware Asynchronous Federated Learning for Heterogeneous Medical Edge Devices**.

GitHub: <https://github.com/meteorboyF/Ham-FL.git>

## Placeholder Warning

This repository currently contains scaffolds, procedures, tests, and paper placeholders only. Real experiments must still be run on the physical devices before any accuracy, convergence, utilization, thermal, fairness, or runtime claims can be made.

## Novelty Summary

HAM-FL studies asynchronous federated learning with a scheduler that can combine static device capability, live thermal headroom, live memory/VRAM headroom, historical EMA completion time, optional fairness balancing, and exponential staleness discounting.

## Repository Structure

- `hamfl/`: Python package for configuration, telemetry, scheduling, aggregation, logging, models, datasets, and runners.
- `scripts/`: setup-adjacent experiment entry points.
- `docs/`: experiment procedure and reproducibility documents.
- `paper/`: IEEE Access manuscript skeleton, references, figures, and tables.
- `third_party/fedcompass/`: adapter notes for the official FedCompass implementation.
- `tests/`: pytest tests that require no GPUs and no dataset.

## Quick Start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest
python scripts/smoke_test.py
```

## Setup

Windows:

```powershell
setup.bat
```

Linux:

```bash
bash setup.sh
```

macOS M1:

```bash
bash setup_macos.sh
```

Jetson Orin Nano:

```bash
bash setup_jetson.sh
```

## Commands

Local simulation:

```bash
python scripts/run_local_simulation.py --config configs/default.yaml
```

Distributed server:

```bash
python scripts/run_distributed_server.py --config configs/default.yaml --host 0.0.0.0 --port 8080
```

Distributed client:

```bash
python scripts/run_distributed_client.py --config configs/default.yaml --client-id client_t2 --server-address T1_IP:8080
```

Generate figures:

```bash
python scripts/generate_figures.py
```

Build paper:

```bash
cd paper
latexmk -pdf main.tex
```

Make targets:

```bash
make setup
make test
make smoke
make figures
make paper
make clean
```
