#!/usr/bin/env python3
"""A cron job confesses to running every minute instead of monthly.

The apology count is computed, not typed from memory: a 30-day month
holds 43,200 minutes, one of which was the intended run, leaving
43,199 extra visits to apologise for. Formatting that number with its
comma keeps the excuse honest and the joke specific.
"""

import os
from pathlib import Path

MINUTES_IN_A_30_DAY_MONTH = 30 * 24 * 60
EXTRA_RUNS = MINUTES_IN_A_30_DAY_MONTH - 1  # the monthly run was allowed

MAX_CHARS = 140  # bounty gate: entry.txt holds 1-140 characters


def excuse() -> str:
    """Build the one-line confession around the computed apology count."""
    confession = "Sorry: '* * * * *' is not monthly with enthusiasm."
    debt = f"I owe everyone {EXTRA_RUNS:,} apologies, a calendar, and quieter confidence."
    return f"{confession} {debt}"


def assert_within_gate(text: str) -> None:
    """Refuse anything that is not one trimmed line inside the gate."""
    if text.strip() != text or "\n" in text:
        raise SystemExit("excuse must be a single trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"excuse is {len(text)} chars; gate is 1-{MAX_CHARS}")


def output_directory() -> Path:
    """Harness variable first, plain variable second, /output last."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.getenv(name, "").strip()
        if chosen:
            return Path(chosen)
    return Path("/output")


def main() -> None:
    text = excuse()
    assert_within_gate(text)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {destination} ({len(text)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
