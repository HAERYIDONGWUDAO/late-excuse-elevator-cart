#!/usr/bin/env python3
"""Entry program: writes the bounty entry to /output/entry.txt."""
import os

ENTRY = 'I left on time, but the elevator stopped on every floor for lobby-bound neighbors, then my bus driver paused to rescue a runaway shopping cart — I have witnesses and no dignity.'


def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    return cleaned


def write_entry(text):
    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
