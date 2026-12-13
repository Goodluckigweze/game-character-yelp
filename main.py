#!/usr/bin/env python3
"""One-line Yelp review from a game character about how you play."""

import os

LINE = (
    "1 star: Maya left me paused nose-to a cave wall for 9 days, sword drawn. "
    "Update: she returned, killed the dragon in 40 seconds, cried at my cutscene. "
    "5 stars, abandon me again."
)


def main() -> None:
    assert len(LINE) <= 199, f"line too long: {len(LINE)} chars"
    assert LINE.isascii(), "line must be pure ASCII"
    assert "\n" not in LINE, "line must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
