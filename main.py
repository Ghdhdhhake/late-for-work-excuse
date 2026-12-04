#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

The contest asks for the single funniest one-line excuse for being
late to work. The entry is at most 120 characters on one line; the
assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 118 characters — the snooze button filed for overtime.
ENTRY = "My alarm went off, I hit snooze, and the snooze button filed for overtime. I have been negotiating with it ever since."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
