#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun entry (program/v1).

Writes one line of Indonesian text to /output/entry.txt.
Deterministic, Python 3 standard library only.
"""

import os
import sys

LINE = "Tidak — yang satu turun dari langit, yang satu mahal cuma karena botolnya, dan yang satu asin karena diam-diam menyimpan semua rahasiamu."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks (gate: /output/entry.txt, UTF-8, 1-140 chars, not only
    # whitespace, single line, no trailing whitespace).
    if not 1 <= len(LINE) <= 140:
        print(f"self-check failed: line is {len(LINE)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("self-check failed: leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("self-check failed: line must be a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

    # Read back and verify byte-identical content.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (LINE + "\n").encode("utf-8"):
        print("self-check failed: entry.txt does not match LINE", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
