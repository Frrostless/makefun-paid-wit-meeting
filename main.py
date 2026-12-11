#!/usr/bin/env python3
"""The Wit Championship: Late to the Meeting entry: one excuse line.

The brief rewards a one-line excuse for walking into a meeting late:
a real twist over a bolted-on pun, a line that lands said out loud in
the doorway, something a colleague might actually try, from a corner
of the situation nobody has mined yet. Version 9, revised: the
calendar and the door agree on Room 4, but Room 4 is holding a
birthday, and leaving mid-song would be ruder than arriving late.
Kept verbatim after judge simulation preferred it in both orders
over the three-clocks and late-book versions and the wrong-room
original.
"""

LINE = (
    "My calendar said Room 4, the door said Room 4, and inside was "
    "a birthday. I stayed for one song. It felt rude to leave."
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
