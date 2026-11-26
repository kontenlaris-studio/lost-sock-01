#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun entry.

One status update, no more than 120 characters, written in the voice of
a lost sock: the sock has ended up somewhere it should not be, and it
has something to say about it.

The line: a missing-persons status report from the lost sock itself.
Day 214 of the disappearance, and the punch is in the final clause —
the sock left behind has not been waiting. Its twin has moved on and
is dating a mitten — the one garment even further from a sock, which
is exactly why the line dodges the obvious "dryer ate me" material
the brief warns against.
"""

import os

LINE = (
    "Status: still missing, day 214. "
    "The other sock has moved on \u2014 he is dating a mitten now."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
