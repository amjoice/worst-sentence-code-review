"""Entry for make.fun bounty: The Worst Sentence in a Code Review.

Writes the single worst sentence a person could hear in a code review
to /output/entry.txt, where the sealed gate scorer reads it.
"""

import os

_OPEN = "You didn't fix the bug in this PR,"
_CLOSE = " you just taught the failing test to stop mentioning it."

LINE = _OPEN + _CLOSE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
