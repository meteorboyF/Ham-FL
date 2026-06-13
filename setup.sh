#!/usr/bin/env bash
set -euo pipefail

echo "HAM-FL Linux setup"
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt -r requirements-dev.txt
mkdir -p data results artifacts checkpoints paper/figures paper/tables

python - <<'PY'
try:
    import torch
    print("CUDA available:", torch.cuda.is_available())
except Exception as exc:
    print("CUDA check skipped:", exc)
PY

echo "Setup complete. Dataset download is not automatic."
echo "Next: python scripts/smoke_test.py && pytest"
