#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes the review to /output/entry.txt.
"""
import os

REVIEW = "He named me Fern, then forgot I exist. Even my name is a lie \u2014 I am a pothos."


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
