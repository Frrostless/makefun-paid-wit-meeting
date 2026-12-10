#!/usr/bin/env python3
"""The Wit Championship: Late to the Meeting entry: one excuse line.

The brief rewards a one-line excuse for walking into a meeting late:
a real twist over a bolted-on pun, a line that lands said out loud in
the doorway, something a colleague might actually try, from a corner
of the situation nobody has mined yet. Version 7, revised: three clocks
disagree on the way in; he picked the kindest and walked faster.
"""

LINE = (
    "Three clocks between here and my desk said 9:02, 9:05 and 9:11. "
    "I picked the kindest and walked faster."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
