#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun entry.

Writes a single funny sentence (at most 280 characters) about opening
the fridge at midnight to /output/entry.txt. Pure standard library.
"""

import os
from pathlib import Path

LINE = (
    "At midnight I opened the fridge like a slot machine and won the "
    "emergency cheese I'd hidden from myself, proving past me knew "
    "exactly who the disaster would be."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE, "written entry does not round-trip"


if __name__ == "__main__":
    main()
