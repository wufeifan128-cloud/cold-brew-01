"""Cold brew concentrate entry.

Exact grams, grind cue, steep and dilution inside the cap,
plus the pro secret: never squeeze the grounds.
"""

import os

LINE = (
    "60g coarse-ground coffee + 500g cold water in a jar, fridge "
    "16h; cloth-strain, dilute 1:1 over ice. Secret: never squeeze "
    "the grounds — that pulls the bitterness in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
