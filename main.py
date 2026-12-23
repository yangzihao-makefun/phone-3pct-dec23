#!/usr/bin/env python3
"""One line: a phone at 3% says its last words.

At 3% every tap is a budget decision. The phone lays out
the owner's three worst options - the ex, the boss, and
the flashlight that is never only on for one second - and
lets the battery make the choice.
"""

import os

LIMIT = 140
LINE = ("I'm at 3%, so choose wisely: your ex, your boss, or "
        "the flashlight you swear you'll only use for one second.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 23: three options, one battery; the
# flashlight punchline stays last, output unchanged.
# Tested Dec 23: entry.txt is 108 characters, inside the 140 cap.
