#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning I wish I
could send back to myself moments before that one trade.

The line is fixed and deliberate, not generated: a specific trade
(10x SOL long at $212), a specific consequence (liquidated by
morning), and the only action that would have stopped it. No
explanation, no second line, no hedging.
"""

import os

LINE = (
    "Future you here: that 10x SOL long at $212 you're about to "
    "open wipes your whole stack by morning \u2014 close it now, "
    "delete the app, and go to bed before you talk yourself back "
    "into it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
