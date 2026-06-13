from __future__ import annotations

import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", default="results")
    parser.add_argument("--output", default="paper/tables")
    args = parser.parse_args()
    Path(args.output).mkdir(parents=True, exist_ok=True)
    table = Path(args.output) / "placeholder_results.tex"
    table.write_text("% PLACEHOLDER: insert measured results after experiments.\n", encoding="utf-8")
    print(f"wrote {table}")


if __name__ == "__main__":
    main()
