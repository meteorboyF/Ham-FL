from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/default.yaml")
    parser.parse_args()
    raise NotImplementedError("Local simulation scaffold is not a real experiment yet.")


if __name__ == "__main__":
    main()
