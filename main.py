#!/usr/bin/env python3
"""Write the bathroom-mirror note entry to the output directory.

The note is a single line (<=140 chars): a concrete morning scene --
coffee on, keys in the fruit bowl again -- closing on the compliment.
"""
import os
from pathlib import Path

ENTRY = "Morning, love \u2014 coffee's on, your keys are in the fruit bowl again, and yes, you still look like my favorite decision."
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return the entry stripped, rejecting empty/overlong/multiline text."""
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return text
def output_dir() -> Path:
    """Resolve where entry.txt goes: env override, /output, else ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    line = validate(ENTRY)
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(len(line))
if __name__ == "__main__":
    main()
