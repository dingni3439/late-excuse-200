"""Funniest one-line excuse for being late (max 200 characters).

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it. The line is 152 characters, inside the competition's
1-200 character gate, and a single line.
"""

import os

LINE = "My alarm clock went on strike, my calendar moved the meeting without telling me, and my cat sat on the snooze button - I was late by committee decision."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE, "line must fit the 1-200 gate on one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
