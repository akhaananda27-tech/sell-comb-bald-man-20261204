#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Sell a Comb to a Bald Man in One Line.

Reads the one-line sales pitch from line.txt beside this file and prints it.
"""

import os
from pathlib import Path


def main() -> None:
    line_path = Path(__file__).resolve().parent / "line.txt"
    line = line_path.read_text(encoding="utf-8").strip()
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "output.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
