#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: Dead Letters.

Writes the pitch to /output/entry.txt. Stdlib only, no network,
no reading files outside the repo. Deterministic output.
"""

import os

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"

TEXT = (
    "Name: Dead Letters\n"
    "Hook: You sort undeliverable mail for the dead, and every envelope "
    "you open already remembers one thing about you.\n"
    "Core loop: Clock in, slit the first envelope, read its one-line plea, "
    "then slide it under Return, Burn, or Deliver before the candle burns down.\n"
    "Why replay: Each night draws 12 unseen letters from a 200-letter deck, "
    "and one letter per run is addressed to you, changing which door is safe.\n"
)


def main():
    created = False
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        created = True
    if created:
        os.chmod(OUTPUT_DIR, 0o755)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(ENTRY_PATH, 0o644)


if __name__ == "__main__":
    main()
