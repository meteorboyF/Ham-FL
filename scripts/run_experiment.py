from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    parser.add_argument("--strategy", required=True)
    parser.add_argument("--mu", type=float, default=None)
    parser.add_argument("--buffer-size", type=int, default=None)
    parser.parse_args()
    raise NotImplementedError("Experiment runner scaffold must be implemented before producing results.")


if __name__ == "__main__":
    main()
