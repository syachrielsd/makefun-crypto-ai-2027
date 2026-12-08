#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

make.fun entry for u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.
Writes one bold prediction line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(or /output/entry.txt when the variable is unset).

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

# Sources resolve from this file's own directory, never from the
# process working directory, so the grader can run it from anywhere.
HERE = Path(__file__).resolve().parent

LINE_FILE = HERE / "entry_line.txt"


def load_line() -> str:
    """Read the winning line from the repo's own entry_line.txt.

    The file is the single source of truth, so the line humans read in
    the repo is byte-for-byte the line the program emits. A trailing
    newline in the file is stripped; anything else is kept verbatim.
    """
    text = LINE_FILE.read_text(encoding="utf-8")
    if text.endswith("\n"):
        text = text[:-1]
    return text


def main() -> None:
    line = load_line()
    # Self-check against the competition gate before writing anything:
    # one line, 1-200 characters, not only whitespace.
    if not line or line != line.strip():
        raise SystemExit("entry line must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry line is {len(line)} chars, outside the 1-200 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
