#!/usr/bin/env python3
"""Write the one-line late excuse as entry.txt.

Diplomacy failed at dawn: the snooze was negotiated, and both sides
fell asleep during the talks.
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my alarm and I negotiated a five-minute snooze, "
    "then we both fell asleep during the talks."
)
MAX_CHARS = 160


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    # One-line excuse: reject edge whitespace/newlines so the file
    # content stays exactly the sentence, with nothing to trim.
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        print("entry must be one line without edge whitespace", file=sys.stderr)
        return 1

    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
