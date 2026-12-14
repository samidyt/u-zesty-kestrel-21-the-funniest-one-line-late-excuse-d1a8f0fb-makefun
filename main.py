"""The Funniest One-Line Late Excuse — make.fun entry.

Writes one single-sentence excuse for being late to /output/entry.txt.
"""

import os

# Tightened in pass 2: dropped "in my" and "single" so the one beat —
# a toddler applauding every floor — lands with no filler words.
LINE = (
    "Sorry I'm late, a toddler pressed every elevator button "
    "and applauded at every floor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
