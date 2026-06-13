# HAM-FL Experiment Procedure

This procedure defines how experiments will be run for **HAM-FL: Hardware-Aware Asynchronous Federated Learning for Heterogeneous Medical Edge Devices**.

Important: no measured claims are present in this repository yet. Every result, figure, and table remains `PLACEHOLDER` or `TODO` until experiments are executed on the physical devices.

## 1. Research Objective

Evaluate whether a hardware-aware asynchronous FL scheduler can reduce wall-clock time to target accuracy and improve resource-aware participation across heterogeneous medical edge devices when compared with synchronous and asynchronous baselines.

## 2. Hardware List

- T1: RTX 5060 Ti desktop, fastest client and default Flower server host.
- T2: Apple M1 MacBook, PyTorch MPS client.
- T3: GTX 1060 desktop/workstation, CUDA client.
- T4: Jetson Orin Nano, JetPack-compatible PyTorch client.

## 3. Network Topology

All machines should be on the same trusted LAN or VPN. The Flower server exposes a configured host and port, defaulting to `0.0.0.0:8080` on T1. Clients connect to the server using T1's LAN/VPN IP address.

## 4. Flower Server Device

T1 runs the Flower server by default because it is the fastest machine and can also host result aggregation and paper artifact generation.

## 5. Client Mapping

- `client_t1`: RTX 5060 Ti desktop.
- `client_t2`: Apple M1 MacBook.
- `client_t3`: GTX 1060 desktop/workstation.
- `client_t4`: Jetson Orin Nano.

Sensitivity experiments will later permute these mappings. Until then, this mapping is a planned default, not a measured result.

## 6. Teammate Dependency Installation

Windows teammates run:

```powershell
setup.bat
```

Linux teammates run:

```bash
bash setup.sh
```

Apple M1 teammates run:

```bash
bash setup_macos.sh
```

Jetson teammates run:

```bash
bash setup_jetson.sh
```

## 7. Fed-ISIC2019 Preparation

Do not commit datasets. Place Fed-ISIC2019 / FLamby data under `data/` or another ignored path. Use:

```bash
python scripts/prepare_data.py --dataset fed_isic2019 --data-root data/fed_isic2019
```

The script documents expected locations and fails clearly until the real dataset preparation workflow is completed.

## 8. Local Smoke Test

Run a tiny fake workflow that does not use the real dataset or GPUs:

```bash
python scripts/smoke_test.py
```

This verifies config loading, null telemetry, scheduler scoring, aggregation scaffolds, logging, and placeholder figure generation. It is not an experiment.

## 9. Local Simulation Without Real Devices

```bash
python scripts/run_local_simulation.py --config configs/default.yaml
```

This command is a scaffold. It must not be used as evidence for paper claims until implemented and validated.

## 10. Distributed Flower Experiments

Start the server on T1, then start one client process on each device. Store all logs under `results/<run_id>/`.

## 11. Start the Server

```bash
python scripts/run_distributed_server.py --config configs/default.yaml --host 0.0.0.0 --port 8080
```

## 12. Start Each Client

On each machine:

```bash
python scripts/run_distributed_client.py --config configs/default.yaml --client-id client_t2 --server-address T1_IP:8080
```

Replace `client_t2` with the matching client ID.

## 13. Telemetry Collection

- NVIDIA desktop GPUs: NVML via `pynvml` / `nvidia-ml-py`.
- Apple M1: `torch.mps` memory APIs, optionally `powermetrics` or `asitop` if available.
- Jetson Orin Nano: `tegrastats`, optionally `jtop` / `jetson-stats`.

Do not use `asitop` for Jetson.

## 14. Log Storage

Each run writes:

- `results/<run_id>/metrics.jsonl`
- `results/<run_id>/metrics.csv`
- `results/<run_id>/telemetry.jsonl`
- `results/<run_id>/scheduler_components.jsonl`
- `results/<run_id>/config.yaml`

## 15. W&B or Local Logging

Local CSV/JSONL logging is the default. W&B may be enabled later with a config flag, but no W&B dependency is required for tests.

## 16. FedAvg

```bash
python scripts/run_experiment.py --config configs/default.yaml --strategy fedavg
```

## 17. FedProx

```bash
python scripts/run_experiment.py --config configs/default.yaml --strategy fedprox --mu 0.01
```

## 18. FedBN

```bash
python scripts/run_experiment.py --config configs/default.yaml --strategy fedbn
```

## 19. FedBuff

```bash
python scripts/run_experiment.py --config configs/default.yaml --strategy fedbuff --buffer-size 4
```

## 20. FedCompass Adapter

Clone the official implementation separately under `third_party/fedcompass/external/` if needed, then parse outputs into the HAM-FL schema:

```bash
python scripts/run_fedcompass_adapter.py --input third_party/fedcompass/results --output results/fedcompass_adapter.jsonl
```

## 21. HAM-FL Variants

```bash
python scripts/run_experiment.py --config configs/default.yaml --strategy hamfl_ema
python scripts/run_experiment.py --config configs/default.yaml --strategy hamfl_telemetry
python scripts/run_experiment.py --config configs/default.yaml --strategy hamfl_static_ema
python scripts/run_experiment.py --config configs/default.yaml --strategy hamfl_telemetry_ema
python scripts/run_experiment.py --config configs/default.yaml --strategy hamfl_full
python scripts/run_experiment.py --config configs/default.yaml --strategy hamfl_fair
```

## 22. Ablations

```bash
python scripts/run_ablation.py --config configs/default.yaml
```

## 23. Lambda Sweep

```bash
python scripts/run_ablation.py --config configs/default.yaml --sweep staleness_lambda --values 0.0,0.05,0.1,0.2,0.5
```

## 24. Client-Device Mapping Sensitivity

```bash
python scripts/run_ablation.py --config configs/default.yaml --sweep device_mapping
```

## 25. Generate Plots

```bash
python scripts/generate_figures.py
```

All generated placeholders must visibly say `PLACEHOLDER` or `TO BE REPLACED AFTER EXPERIMENTS`.

## 26. Export Tables

```bash
python scripts/export_tables.py --results results --output paper/tables
```

Tables remain placeholders until real results exist.

## 27. Update Paper Placeholders

After experiments, replace placeholder text only with values traceable to `results/<run_id>/` logs. Each replacement must include the run ID and config commit or archive hash in notes.

## 28. Fabrication Check Before Submission

Before submission:

- Search for `PLACEHOLDER` and `TODO`.
- Verify every numerical result against raw logs.
- Confirm every figure is generated from real result files.
- Confirm every BibTeX entry maps to a real paper or documentation page.
- Confirm no unsupported claims are made about accuracy, speedup, energy, thermal stability, or fairness.
