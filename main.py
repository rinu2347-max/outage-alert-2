"""Outage Alert — make.fun entry."""

import os
from pathlib import Path

ENTRY = "Production is napping. (the deploy went fine, the database just needs a little lie-down)"


def main() -> None:
    assert ENTRY == "Production is napping. (the deploy went fine, the database just needs a little lie-down)"
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir) / "output" / "entry.txt"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
