#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original office joke, one line, to /output/entry.txt.
Standard library only; no network, no external binaries.
"""

import os

JOKE = (
    "My performance review said I should be more visible at work, "
    "so now I stand silently behind my manager in every meeting until he notices me."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, f"joke must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
