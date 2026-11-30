#!/usr/bin/env python3
"""Entry for make.fun bounty u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.

Writes one first-person line, in the washing machine's own voice, to
/output/entry.txt. Stdlib only; no network, no purchases, no side effects
beyond the single output file.
"""

from pathlib import Path

ENTRY = (
    "I locked the door and ate the key. Your laundry isn't clean "
    "\u2014 it's a hostage, and my ransom is one capful of fabric softener."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def validate_entry(text: str) -> str:
    """Strip and gate-check the line; returns the cleaned entry."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must be non-whitespace")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry length {len(cleaned)} exceeds {MAX_CHARS} chars")
    return cleaned


def main() -> None:
    text = validate_entry(ENTRY)
    # The line is a single sentence pair: setup, then the twist in the
    # last words. Keep it on one line so the gate sees exactly one entry.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
