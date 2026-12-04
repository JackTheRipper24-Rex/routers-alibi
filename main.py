#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line in the router's own voice to /output/entry.txt.
Pure Python stdlib, deterministic, no network.
"""

import os

ENTRY = "I didn't drop you — your microwave and I had a custody battle over the 2.4GHz band, and it won."


def main() -> None:
    # Gate check: 1-140 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise ValueError("entry must be 1-140 characters")
    # One-line bounty: the entry must be a single line.
    if "\n" in ENTRY:
        raise ValueError("entry must be one line")
        raise ValueError("entry must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
