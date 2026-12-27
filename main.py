#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — one-line make.fun entry.

Writes the entry line to /output/entry.txt, falling back to a local
output/entry.txt when /output is not writable.
"""

import os

# Tournament winner (see NOTES.md): detector confession, course-by-course
# review structure, and the universal household denial as the closer.
LINE = 'I taste only smoke: course one steam, course two charcoal, dessert everyone opening windows saying "it\'s fine."'


MAX_CHARS = 180


def validate(line: str) -> str:
    """Gate: UTF-8, 1-180 characters, not only whitespace, single line.

    Every check mirrors the sealed scorer so a line that passes here
    cannot fail the gate on length, blankness, line breaks, surrounding
    whitespace, or encoding.
    """
    assert isinstance(line, str), "line must be a string"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert line.strip(), "line must not be only whitespace"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.encode("utf-8").decode("utf-8") == line, "line must be valid UTF-8"
    return line


def main():
    line = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(path)
    print(line)


if __name__ == "__main__":
    main()
