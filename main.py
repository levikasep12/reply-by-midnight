#!/usr/bin/env python3
"""The office one-liner.

Writes one short original office-life joke to /output/entry.txt.
Standard library only, no network, no input files, deterministic:
every run writes the same bytes from any working directory.

The joke turns on a recognisable piece of working life: the
manager's late-night "no need to reply tonight", which every
coworker can translate.
"""

from pathlib import Path

# The joke itself: one short office-life one-liner.
LINE = (
    "My manager's 'no need to reply tonight' arrived at 11:48 p.m., "
    "which in our office is legally a reply-by-midnight."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        raise ValueError("line must be one line of 1-200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
