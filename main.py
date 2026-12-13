#!/usr/bin/env python3
"""Write the bathroom-mirror note entry to the output directory.

The note is a single line of at most 140 characters. It opens on a
concrete morning scene -- the coffee is already on and the keys are
in the fruit bowl again -- and closes on the compliment, which is
the part meant to stick to the mirror and to the reader.
"""

import os
from pathlib import Path

ENTRY = "Morning, love \u2014 coffee's on, your keys are in the fruit bowl again, and yes, you still look like my favorite decision."
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return the entry stripped of surrounding whitespace.

    Raises ValueError when the entry is empty, spans more than one
    line, or exceeds the character limit for the competition.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be a single line of printable text")
    if "  " in text:
        raise ValueError("entry must not contain repeated spaces")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, limit is {MAX_CHARS}"
        )
    return text


def output_dir() -> Path:
    """Resolve where entry.txt should be written.

    An explicit MAKEFUN_OUTPUT_DIR wins, then the harness /output
    directory when it exists and is writable, and finally an
    output folder beside this file for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    """Validate the note, write it out, and print its length."""
    line = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(len(line))


if __name__ == "__main__":
    main()
