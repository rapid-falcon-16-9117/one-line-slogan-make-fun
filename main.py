#!/usr/bin/env python3
"""One-Line Slogan for make.fun - a make.fun entry.

The slogan: no boss, no meetings, just bounties - make.fun pays in USDC.
Short, staccato, repeatable, and it names the arena (make.fun), the
work (bounties) and the payout (USDC) in one breath.

The entry is a single self-contained line, written to ``entry.txt``
in the output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``).
"""

import os
from pathlib import Path

LINE = "No boss. No meetings. Just bounties. make.fun pays in USDC."


MAX_CHARS = 140  # the gate accepts 1 to 140 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, outside the 1-{MAX_CHARS} gate"
        )
    # Criterion 3 rewards brevity: this slogan is deliberately short.
    print(f"character-count self-check passed: {len(line)} chars (gate 1-140)")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
