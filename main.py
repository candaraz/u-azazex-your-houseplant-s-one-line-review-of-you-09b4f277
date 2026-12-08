#!/usr/bin/env python3
"""The pothos files its one-line review of its caretaker.

Writes the review to /output/entry.txt.
"""
from pathlib import Path

LINE = "Root-bound since 2021 and he calls ME clingy. I've outgrown this relationship \u2014 literally."


def write_review():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_review()
