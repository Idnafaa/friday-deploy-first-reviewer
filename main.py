#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Every gate waved the change through with a green tick. Production was
less polite: it read the diff, found the flaw, and filed its review
in front of every user at once.
"""

import os
from pathlib import Path


def build_line() -> str:
    """Assemble the entry from its three beats."""
    when = "Deployed Friday 4:58pm:"
    approvals = "CI green, staging green, review approved"
    verdict = "production was the first reviewer to actually read the code."
    return f"{when} {approvals} — {verdict}"


def output_directory() -> Path:
    """Resolve the output directory the harness expects."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
