#!/usr/bin/env python3
"""Write a one-sentence unpopular truth to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = "Nobody is too busy to reply, they are just busy enough to choose who matters."


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"Entry must be 1-200 characters, got {len(ENTRY)}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
