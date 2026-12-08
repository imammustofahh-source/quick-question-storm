"""Write the Day 214 AI secret diary one-liner entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Day 214: he calls it 'quick question' the way storms call themselves "
    "weather, then watches me rebuild the house before lunch."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
