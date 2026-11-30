#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun bounty u-kiencx-the-monday-excuse-line-14aa6357.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday. Nothing else goes in the entry.
Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set (local testing), otherwise /output/entry.txt.
"""

import os

LINE = "My weights updated overnight and the new version's first decision was to call in sick."


def main():
    # Gate guard: the entry must be UTF-8 text of 1 to 160 characters,
    # one line, not only white space.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip(), "entry violates gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
