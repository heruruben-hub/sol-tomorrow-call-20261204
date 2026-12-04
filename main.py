#!/usr/bin/env python3
"""Write the SOL Tomorrow call to the entry output file.

Entry for the make.fun bounty
u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.
Standard library only; no dependencies.
"""

import os

CALL = (
    "SOL $67.80 tomorrow: the sharpest bounce in crypto after today's "
    "$63.71 washout low, as oversold buyers reclaim the $65.89 close. "
    "Invalid below $63.70, where the relief thesis dies and $62 opens."
)


def write_entry():
    """Write CALL to /output/entry.txt, falling back to ./output/entry.txt."""
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(CALL)
            return path
        except OSError as error:
            last_error = error
            continue
    raise last_error


if __name__ == "__main__":
    output_path = write_entry()
    print(output_path)
    print(CALL)
