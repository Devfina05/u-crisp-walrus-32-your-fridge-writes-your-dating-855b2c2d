"""Your Fridge Writes Your Dating Profile.

Writes exactly one funny line, the dating profile a fridge would
write about its owner from what is inside it, to /output/entry.txt.
The gate is UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

LINE = (
    "Seeking someone to finish what he starts: three mustards, "
    "half a lemon, and a mystery Tupperware from March he still "
    "insists is 'probably fine.' \u2014His fridge"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
