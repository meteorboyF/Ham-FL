from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    parser.add_argument("--client-id", required=True)
    parser.add_argument("--server-address", required=True)
    parser.parse_args()
    raise NotImplementedError("Distributed Flower client scaffold must be completed before real experiments.")


if __name__ == "__main__":
    main()
