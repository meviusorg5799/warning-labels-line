#!/usr/bin/env python3
"""Write the warning-label entry to the output directory.

Reads entry.txt beside this script, validates the make.fun gate
(UTF-8 text, 1-200 characters, not only whitespace, exactly one
sentence), and writes it plus a trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import re
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.txt"

# A sentence boundary is terminal punctuation followed by whitespace and
# an uppercase letter (or the end of the text). Quoted punctuation such as
# the "?" inside 'is it supposed to smoke?' is not a boundary.
_SENTENCE_BOUNDARY = re.compile(r"[.!?](?=\s+[A-Z]|\s*$)")


def load_entry() -> str:
    """Read and validate the entry text."""
    entry_path = Path(__file__).resolve().parent / ENTRY_FILENAME
    if not entry_path.is_file():
        raise SystemExit(f"entry file not found: {entry_path}")
    text = entry_path.read_text(encoding="utf-8")
    text = text.rstrip("\n")
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > 200:
        raise SystemExit(f"entry is {len(text)} characters, over the 200 limit")
    if len(text) < 1:
        raise SystemExit("entry is empty")
    boundaries = _SENTENCE_BOUNDARY.findall(text)
    if len(boundaries) != 1:
        raise SystemExit("entry must be exactly one sentence")
    if not text[-1] in ".!?":
        raise SystemExit("entry must end with terminal punctuation")
    return text


def main() -> int:
    text = load_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / ENTRY_FILENAME
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
