"""Friday deploy one-liner, assembled from review-stage fragments."""

import os
from pathlib import Path

# Each fragment is one checkpoint that claimed everything was fine.
CHECKPOINTS = [
    "Deployed Friday 4:58pm: ",
    "CI green, staging green, ",
    "review approved \u2014 ",
]

# Production, unlike the earlier checkpoints, actually read it.
VERDICT = [
    "production was the first reviewer ",
    "to actually read the code.",
]


def line() -> str:
    return "".join(CHECKPOINTS + VERDICT)


def destination() -> Path:
    chosen = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(chosen) / "entry.txt"


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line(), encoding="utf-8")


if __name__ == "__main__":
    main()
