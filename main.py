#!/usr/bin/env python3
import os
from pathlib import Path
ENTRY = "Morning, love \u2014 coffee's on, your keys are in the fruit bowl again, and yes, you still look like my favorite decision."
def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        dest = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        dest = Path("/output")
    else:
        dest = Path(__file__).resolve().parent / "output"
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(len(ENTRY))
if __name__ == "__main__":
    main()
