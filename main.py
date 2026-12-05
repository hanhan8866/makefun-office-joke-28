#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: one sentence, judged.

Writes the single original office-life joke to /output/entry.txt,
exactly as written, no trailing newline, UTF-8.
"""
import os

LINE = "HR denied my raise with a balloon emoji, which is the only part of my compensation that's gone up this year."

# Office joke gate: under 200 characters, non-empty, not whitespace-only.
if not 0 < len(LINE) < 200 or LINE.isspace():
    raise SystemExit("office joke does not fit the under-200-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
