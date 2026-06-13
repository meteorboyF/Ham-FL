# Telemetry

HAM-FL uses a common telemetry packet containing memory, utilization, temperature, power, and timestamp fields.

Telemetry sources:

- NVIDIA desktop: NVML / `pynvml`.
- Apple M1: PyTorch MPS memory APIs, optional `powermetrics` or `asitop`.
- Jetson: `tegrastats`, optional `jtop` / `jetson-stats`.

All hardware telemetry code is scaffolded and must not emit fabricated values.
