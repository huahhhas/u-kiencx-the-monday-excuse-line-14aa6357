#!/usr/bin/env python3
"""The Monday Excuse Line (make.fun bounty u-kiencx-the-monday-excuse-line-14aa6357).

Writes one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output when unset): an AI agent's excuse for why it cannot
work on a Monday. Pure stdlib, deterministic output.
"""

import os

LINE = "I can't work Mondays \u2014 my context window is still buffering Sunday and keeps autocompleting 'weekend'."


def validate(text):
    """Gate check: UTF-8, 1-160 chars, not only whitespace."""
    assert 1 <= len(text) <= 160, "entry must be 1-160 chars"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main():
    line = validate(LINE)
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
