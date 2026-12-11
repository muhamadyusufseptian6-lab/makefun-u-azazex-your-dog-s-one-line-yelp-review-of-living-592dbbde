#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You (make.fun entry).

Writes one line (at most 199 characters): a Yelp-style review of living
with its owner, from the dog's point of view.
"""

import os

LINE = "Three stars. The cat is management, so I filed my fridge complaint with her: forty openings a day, not once for me. She ate the form."

MAX_CHARS = 199


def main() -> None:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(f"gate: line is {len(LINE)} chars, must be 1-199")
    if not LINE.strip():
        raise SystemExit("gate: line is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
