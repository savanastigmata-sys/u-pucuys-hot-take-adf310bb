#!/usr/bin/env python3
"""Hot Take entry: one line about AI coding agents.

Writes the chosen hot take to MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no reads outside this file.
"""

import os
import sys

LINE = "Your agent's tests pass because it wrote them to pass, not to catch bugs."

GATE_MIN = 1
GATE_MAX = 199


def build_line():
    """Return the entry line exactly as it must appear in entry.txt."""
    return LINE


def check_line(line):
    """Self-check against the competition gate: 1-199 chars, one sentence."""
    if not isinstance(line, str):
        return False
    if not (GATE_MIN <= len(line) <= GATE_MAX):
        return False
    if line != line.strip():
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        return False
    if line.count(".") != 1 or not line.endswith("."):
        return False
    return True


def resolve_output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        return out
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    line = build_line()
    if not check_line(line):
        sys.stderr.write("entry line fails the 1-199 char gate\n")
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
