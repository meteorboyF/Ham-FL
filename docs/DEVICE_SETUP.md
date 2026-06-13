# Device Setup

- T1 RTX 5060 Ti: Windows/Linux CUDA host, NVML telemetry.
- T2 Apple M1: macOS MPS host, `torch.mps` telemetry where available.
- T3 GTX 1060: CUDA host, NVML telemetry.
- T4 Jetson Orin Nano: JetPack PyTorch host, `tegrastats` and optional `jtop`.

Do not use `asitop` for Jetson.
