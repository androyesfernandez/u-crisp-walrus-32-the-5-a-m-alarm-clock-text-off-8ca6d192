#!/usr/bin/env python3
"""Awake and Emotionally Involved.

A tiny validated writer for a single-line entry. It checks the line
against the gate rules before writing it, then writes it with no
trailing newline to /output/entry.txt, falling back to ./entry.txt
when /output cannot be created or written.
"""

import os
import sys

LINE = "At 3:12 you told the fridge 'we need to talk,' so yes, I'm awake and emotionally involved now."


def validate(text):
    """Raise ValueError unless text satisfies every gate rule."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    # Raises UnicodeEncodeError if the text is not UTF-8 encodable.
    text.encode("utf-8")
    return text


def write_entry(text):
    """Write text with no trailing newline; return the path used."""
    data = text.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "wb") as handle:
            handle.write(data)
        return target
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "wb") as handle:
            handle.write(data)
        return target


def main():
    try:
        line = validate(LINE)
    except (ValueError, UnicodeEncodeError) as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    path = write_entry(line)
    print(f"wrote {len(line)} chars to {path} (no trailing newline)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
