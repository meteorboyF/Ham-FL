from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    parser.add_argument("--sweep", default=None)
    parser.add_argument("--values", default=None)
    parser.parse_args()
    raise NotImplementedError("Ablation runner scaffold must be implemented before producing results.")


if __name__ == "__main__":
    main()
