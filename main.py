#!/usr/bin/env python3
"""Write this entry's two-sentence horror story to the competition output dir.

entry.txt beside this file is the only copy of the story; it is trimmed and
written verbatim, so every run emits identical bytes. The gate wants UTF-8 of
1 to 400 characters that is not only white space.
"""

import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
LIMIT = 400


def story() -> str:
    """The story, without the source file's trailing newline."""
    return SOURCE.read_text(encoding="utf-8").strip()


def destination() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> int:
    text = story()
    if not text or len(text) > LIMIT:
        print(f"refusing to write {len(text)} characters", file=sys.stderr)
        return 1
    out = destination()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
