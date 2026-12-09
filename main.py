#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — entry program.

Writes exactly one line about being lazy to entry.txt in the output
directory. The output directory comes from MAKEFUN_OUTPUT_DIR:
  - unset  -> ./out (relative to the repository root)
  - absolute -> used as-is
  - relative -> resolved from the repository root
The program never deletes or recreates the output directory; it only
creates it if it does not exist yet and writes the single file.
"""

import os
import sys
from pathlib import Path

LINE = (
    "The remote fell behind the couch on Monday, and since then "
    "I've watched three whole shows on my phone rather than reach "
    "six inches to the left."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return (Path(__file__).resolve().parent / p).resolve()


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"entry line is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Self-check: what was written must be exactly the intended line.
    written = target.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE, "entry.txt content mismatch"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
