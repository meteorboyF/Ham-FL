#!/usr/bin/env bash
set -euo pipefail

echo "HAM-FL macOS Apple Silicon setup"
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt -r requirements-dev.txt
mkdir -p data results artifacts checkpoints paper/figures paper/tables

python - <<'PY'
try:
    import torch
    print("MPS built:", torch.backends.mps.is_built())
    print("MPS available:", torch.backends.mps.is_available())
except Exception as exc:
    print("MPS check failed:", exc)
PY

echo "If MPS is unavailable, verify Apple Silicon Python, PyTorch version, and macOS version."
echo "Dataset download is not automatic."
