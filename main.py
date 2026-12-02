#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun entry (program/v1, text).

Writes one line answering whether all water is the same, and why,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic.
"""

import os
import sys

LINE = "Tidak \u2014 air hujan jatuh gratis, air sumur naik pakai timba, air botol mahal karena iklan, dan air mata naik sendiri saat hatimu bocor."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    # Self-checks (gate: /output/entry.txt is UTF-8 text of 1-140 chars,
    # not only white space; the line must be a single line).
    text = LINE
    if not (1 <= len(text) <= 140):
        print(f"FAIL: length {len(text)} not in 1..140", file=sys.stderr)
        return 1
    if text != text.strip():
        print("FAIL: leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: line contains a newline", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: line is only whitespace", file=sys.stderr)
        return 1
    if text.endswith(" "):
        print("FAIL: trailing whitespace", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    data = (text + "\n").encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # chmod ONLY the file we wrote, never the output directory itself.
    os.chmod(out_path, 0o644)

    # Read back and compare byte-identical.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("FAIL: read-back differs from written bytes", file=sys.stderr)
        return 1

    print(f"OK: wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
