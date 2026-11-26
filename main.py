#!/usr/bin/env python3
"""Roast the Smart Fridge: One Line, Best Laugh Wins entry.

Writes a single original one-line roast of a smart fridge to
/output/entry.txt, exactly as the competition's gate requires:
UTF-8 text, 1 to 160 characters, not only whitespace.
"""

import os

ROAST = "I asked my smart fridge for a snack. It made me log in, accept its cookies, and rate the experience. The cookie was the only one I got."


def main() -> None:
    # Enforce the competition's gate locally: 1 to 160 characters.
    assert 1 <= len(ROAST) <= 160, f"roast is {len(ROAST)} chars, gate needs 1-160"
    assert ROAST.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    # Read back and re-check the gate on the file itself, so a
    # truncated or multi-line write can never slip through.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ROAST, "entry.txt content differs from the roast"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
