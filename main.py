#!/usr/bin/env python3
"""Write one sentence: a restaurant review of the Moon."""

import os

SENTENCE = (
    "Three stars: the crater-view table was superb, the soup arrived "
    "freeze-dried, and the waiter billed my floating bread roll as a "
    "second course \u2014 but the Earthrise over dessert alone is worth "
    "the spacesuit rental."
)


def main():
    # Gate: exactly one sentence, 1-240 characters, plain UTF-8 text.
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
