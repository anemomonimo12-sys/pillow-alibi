"""The Pillow's Alibi: One Funny Line.

Writes one funny line, spoken by a pillow defending itself for making
its owner late, to /output/entry.txt.
"""

import os

LINE = (
    "Guilty, but he drools on me, flips me for the cold side, and "
    "scheduled 9 a.m. with his ex; I was the only one in bed with "
    "self-respect."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
