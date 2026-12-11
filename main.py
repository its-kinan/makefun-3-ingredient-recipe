#!/usr/bin/env python3
"""make.fun entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (1-160 chars) - a 3-ingredient home recipe that tastes
expensive - to entry.txt in the output directory.

Output directory chain (first set wins):
  1. MAKEFUN_OUTPUT_DIR
  2. OUTPUT_DIR
  3. /output

Deterministic: no network, no clock, no randomness, no absolute paths
in the output. The line is a fixed literal.
"""

import os

LINE = "Spaghetti, brown butter, parmesan \u2014 toss hot pasta through nutty brown butter, shower with parmesan, and it eats like a $28 trattoria main."


def resolve_output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    # Gate self-check: the file must hold exactly one line of 1-160 chars.
    if not (1 <= len(LINE) <= 160):
        raise SystemExit("entry line must be 1-160 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if not LINE.strip():
        raise SystemExit("entry line must not be whitespace-only")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline, so the file's
    # bytes are the line itself.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
