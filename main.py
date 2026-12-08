#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin name plus a one-sentence, straight-faced
pitch to /output/entry.txt. Standard library only, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "SockCoin ($SOCK): the only memecoin that guarantees one sock per pair, "
    "burns the other in the wash, and calls it deflation."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry length {len(text)} outside 1-160 characters")
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
