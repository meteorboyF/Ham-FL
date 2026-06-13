from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", default="fed_isic2019")
    parser.add_argument("--data-root", default="data/fed_isic2019")
    args = parser.parse_args()
    raise NotImplementedError(
        f"{args.dataset} preparation must be completed locally at {args.data_root}. "
        "Large datasets are not downloaded automatically."
    )


if __name__ == "__main__":
    main()
