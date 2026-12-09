#!/usr/bin/env python3
"""Best Excuse Wins — writes the entry line to entry.txt.

The program is deterministic: it writes the same bytes on every run.
A self-check gate validates the line against the bounty rules (one
sentence, one line, non-empty) and fails loudly on any violation. The
gate only validates; it never changes the output bytes.
"""

import os
import sys

LINE = (
    "I didn't miss the deadline \u2014 it moved to Tuesday and forgot to tell me, "
    "and my calendar only broke the news on Wednesday."
)


def gate(line):
    """Validate the entry line. Returns an error message or None."""
    if not line:
        return "line is empty"
    if line.strip() != line:
        return "line has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    terminators = sum(line.count(c) for c in ".!?")
    if terminators != 1 or not line.endswith("."):
        return "line must be exactly one sentence"
    return None


def main():
    error = gate(LINE)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
