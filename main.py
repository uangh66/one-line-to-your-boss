#!/usr/bin/env python3
"""One line to your boss you'd never send."""

import os

LINE = (
    "Funny how my idea got ignored in March, 'great thinking!' in the "
    "all-hands in April, and your nephew promoted for it in May — anyway, "
    "about that 'quick question' you sent at 6:04pm on Friday: no."
)
TARGET = "/output/entry.txt"
LIMIT = 200


def validate(text):
    """The gate wants one line of 1-200 characters, not only whitespace."""
    if "\n" in text or not text.strip():
        raise SystemExit("line must be one non-empty line")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("line out of range")
    return text


def deliver(text):
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    deliver(validate(LINE))
