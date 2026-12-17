#!/usr/bin/env python3
"""Explain a data analyst to grandma in one line.

The joke: a data analyst's job is really just reading an absurd pile of
receipts to spot patterns -- here, which biscuits grandma buys while
insisting she never touches them. Everyday comparison, no jargon, and
grandma gets caught out, which is where the laugh is.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Grandma, I'm a data analyst: I read a million receipts so the shop "
    "knows which biscuits you'll pretend you didn't buy."
)


def self_check(text: str) -> None:
    """Fail closed unless the entry passes the bounty gate."""
    # UTF-8 encodable
    text.encode("utf-8", errors="strict")
    if not text.strip():
        raise ValueError("entry must be non-blank")
    if len(text) < 1 or len(text) > 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    # Exactly one sentence: a single terminal period and no other
    # sentence-ending punctuation anywhere in the line.
    stripped = text.strip()
    if not stripped.endswith("."):
        raise ValueError("entry must end with a terminal period")
    if stripped.count(".") != 1:
        raise ValueError(
            f"entry must contain exactly one period, got {stripped.count('.')}"
        )
    if any(mark in stripped for mark in "!?"):
        raise ValueError("entry must not contain '!' or '?' sentence endings")


def main() -> int:
    self_check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
