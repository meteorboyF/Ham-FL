from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8080)
    parser.parse_args()
    raise NotImplementedError("Distributed Flower server scaffold must be completed before real experiments.")


if __name__ == "__main__":
    main()
