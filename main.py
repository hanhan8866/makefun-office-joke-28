#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: one sentence, judged.

Writes the single original office-life joke to /output/entry.txt,
exactly as written, no trailing newline, UTF-8.
"""
import os

LINE = "HR just retitled me 'Full-Time Meeting Attendee,' since my job description now reads simply 'available.'"

# Office joke gate: under 200 characters, non-empty, not whitespace-only.
if not 0 < len(LINE) < 200 or LINE.isspace():
    raise SystemExit("office joke does not fit the under-200-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
