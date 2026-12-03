#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You (variant C).

Writes the cat's one-line review to /output/entry.txt first, then a
repo-root copy guarded in try/except so a read-only repo never crashes.
Deterministic, no network, no secrets, no reads outside the repo.
"""

import os

LINE = "Two stars: he locks the door at night, so I review his bare ankle under the duvet \u2014 it is the only door he leaves open."


def main():
    # Gate: /output/entry.txt must be UTF-8, 1-120 chars, not only whitespace.
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry out of gate range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception:
        pass


if __name__ == "__main__":
    main()
