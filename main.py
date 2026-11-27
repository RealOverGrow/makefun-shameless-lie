#!/usr/bin/env python3
"""The most shameless lie.

Entry: a program that writes one text to /output/entry.txt: a one-line
shameless lie.
"""
import os

LINE = "Of course I read the docs — I read the first paragraph, the error message, and then I asked the AI."

# The entry must be exactly one line.
assert "\n" not in LINE, "LINE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
