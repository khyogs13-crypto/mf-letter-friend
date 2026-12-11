#!/usr/bin/env python3
"""Write one short, warm letter to a friend after their first crypto mistake.

The program writes the letter to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR when that is set). The output is fully
deterministic: the same letter, byte for byte, on every run.
"""

import os

LETTER = (
    "Hey. I heard what happened, and I'm sorry. That hollow feeling, "
    "replaying every click and wondering how you missed it \u2014 I've sat "
    "with that exact feeling, and it is awful.\n"
    "\n"
    "Here's the one thing I wish someone had told me before my first "
    "loss: only ever put in money you can watch disappear without it "
    "changing how you sleep. Not money you can \"afford\" on paper \u2014 "
    "money that can drop and your week stays the same. That one rule "
    "would have saved me more than any chart ever did.\n"
    "\n"
    "You didn't lose your judgment. You paid for a lesson, and lessons "
    "like this stick. Take a breath, step back, and when you're ready, "
    "start small and slow. I'll be right here.\n"
    "\n"
    "\u2014 a friend who's been there."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
