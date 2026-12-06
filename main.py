#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes one line (140 characters or fewer) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping on a
Friday. Standard library only; no network, no clock, no randomness.
"""

import os
import sys

LINE = "It's not a Friday deploy, it's a Friday merge \u2014 the code just happens to be live by the time anyone reads the PR."
MAX_CHARS = 140


def main() -> int:
    if not LINE or not LINE.strip():
        print("entry must not be blank", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"entry is {len(LINE)} chars, over the {MAX_CHARS} cap", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # newline="\n" keeps the written bytes identical on every platform,
    # so the grader's two sandbox runs produce the same file.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("round-trip check failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
