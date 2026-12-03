#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — Make.fun entry.

Writes one line to /output/entry.txt.
Gate: 1-180 UTF-8 characters, at most 25 words, no trailing newline.
"""

import os

LINE = 'WARNING: Contains one (1) human. Prone to overthinking, under-sleeping, and confidently pressing buttons it does not understand.'

# Competition gates: 1-180 UTF-8 characters, at most 25 words.
MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    """Check the entry against the competition gates."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} UTF-8 chars, got {size}"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")


def main():
    text = LINE
    validate(text)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


# Entry for the make.fun bounty — one line, 180 chars and 25 words max.
if __name__ == "__main__":
    main()
