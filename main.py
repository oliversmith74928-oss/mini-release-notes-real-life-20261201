#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog/release-note line (at most 160 characters)
for an everyday habit to MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Deterministic: the output is a fixed string, so two runs
are byte-identical.
"""

import os

ENTRY = (
    "v0.9.8 \u2014 'I'll start Monday' deprecated after 47 Mondays "
    "in a row. Known issue: today is Tuesday."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters and not only whitespace.
    text = ENTRY
    if not 1 <= len(text) <= 160 or not text.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
