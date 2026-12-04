#!/usr/bin/env python3
"""Wallet Horoscope for Next Week — variant A: the saver who just got paid.

Writes one horoscope line (at most 20 words) to /output/entry.txt.
The line is fixed text: a horoscope for a crypto wallet covering next week,
written for the fresh-payday saver who swears he will save this time.
"""

import os

HOROSCOPE = (
    "Next week, payday moon rises: you swear you'll save, "
    "then the dip winks and your wallet eats ramen again."
)


def main() -> None:
    # The horoscope must be a single line of at most 20 words and
    # 1-140 characters, so validate before writing anything.
    words = HOROSCOPE.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(HOROSCOPE) <= 140, f"length {len(HOROSCOPE)} out of range"
    assert "\n" not in HOROSCOPE, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
