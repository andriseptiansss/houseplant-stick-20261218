#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes the houseplant's one-line text message to /output/entry.txt
(and prints it). The line is plain, specific, and texted like a
person would type it: a week of neglect, the owner's beach photos,
and the plant's new career as a stick.
"""

import os

LINE = "day 7 no water, you're posting beach pics, cool cool. i'm a $12 stick now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
