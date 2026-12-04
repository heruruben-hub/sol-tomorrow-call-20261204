#!/usr/bin/env python3
"""Write a one-call Solana price prediction for 5 Dec 2026.

The entry is a single concrete call: a target closing level, the market
driver behind it, and a checkable invalidation level. It is written as
UTF-8 text (1-300 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "SOL closes near $69.50 on 5 Dec 2026: the $62.35 intraday low held "
    "after a month-long -29% slide, so oversold short-covering drives a "
    "relief bounce toward the $70.90 day high before sellers return. "
    "Invalidated by a daily close below $62.30."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 300:
        raise ValueError(f"entry must be 1-300 characters, got {len(ENTRY)}")

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
