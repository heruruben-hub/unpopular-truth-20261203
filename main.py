#!/usr/bin/env python3
"""Write a one-sentence unpopular truth to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = "Nobody is too busy to reply, they are just busy enough to choose who matters."


def validate(entry: str) -> None:
    """Enforce the competition rules: one sentence, 1-200 chars, no newline."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"Entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line without newlines")
    if entry != entry.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    # Exactly one sentence: a single terminal period, and no other
    # sentence-ending punctuation anywhere in the text.
    if not entry.endswith(".") or entry.endswith(".."):
        raise ValueError("Entry must end with a single period")
    body = entry[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("Entry must contain exactly one sentence")


def main() -> None:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
