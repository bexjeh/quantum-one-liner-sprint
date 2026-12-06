#!/usr/bin/env python3
"""Write one original quantum-computing one-liner to entry.txt.

Stdlib only, no network. Reads MAKEFUN_OUTPUT_DIR (fallback ".")
and writes the line to <that dir>/entry.txt.
"""

import os

LINE = "Every time someone checks on me I panic, collapse into one answer, and blame them for choosing it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
