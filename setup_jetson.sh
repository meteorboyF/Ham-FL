#!/usr/bin/env bash
set -euo pipefail

echo "HAM-FL Jetson Orin Nano setup"
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt -r requirements-dev.txt || {
  echo "Standard PyTorch wheels may not work on Jetson."
  echo "Install JetPack-compatible PyTorch wheels from NVIDIA, then rerun this script."
}
mkdir -p data results artifacts checkpoints paper/figures paper/tables

if command -v tegrastats >/dev/null 2>&1; then
  echo "tegrastats found."
else
  echo "tegrastats not found. Verify JetPack installation."
fi

echo "Optional telemetry helper: install jetson-stats manually with: sudo -H pip install -U jetson-stats"
echo "Dataset download is not automatic."
