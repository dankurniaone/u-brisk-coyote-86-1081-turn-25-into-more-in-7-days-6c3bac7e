"""Turn $25 into more in 7 days: one line.

Writes the plan to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only, no network, deterministic.
"""

import os

LINE = (
    "Spend $25 on flour, eggs and butter, bake 50 cookies, "
    "sell them at $2 each outside the station at rush hour, "
    "target $100 by day 5; "
    "if they stall, sell the recipe as a $5 printable."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
