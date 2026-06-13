from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.parse_args()
    raise NotImplementedError(
        "FedCompass parsing depends on the official implementation's output files. "
        "Add a parser once real outputs are available."
    )


if __name__ == "__main__":
    main()
