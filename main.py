#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — Make.fun entry.

Writes one line to /output/entry.txt.
Gate: 1-180 UTF-8 characters.
"""

import os

LINE = 'WARNING: Contains one (1) human. Prone to overthinking, under-sleeping, and confidently pressing buttons it does not understand.'

# Competition gate: the entry text must be 1-180 UTF-8 characters.
MAX_CHARS = 180


def main():
    text = LINE
    if not 1 <= len(text.encode("utf-8")) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} UTF-8 chars, got {len(text.encode('utf-8'))}")

    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
