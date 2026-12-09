#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the winning one-line review to /output/entry.txt, exactly as
the competition requires: one line, UTF-8, 1-199 characters.
"""

import os

ENTRY = "One star. He left a good job to 'find himself', then found me instead and now pays rent with money he calls 'runway'. I am the runway."


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Verify what was actually written: read it back and require the
    # exact bytes (single line, exact character count, UTF-8).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written entry does not match ENTRY"
    print(ENTRY)


if __name__ == "__main__":
    main()
