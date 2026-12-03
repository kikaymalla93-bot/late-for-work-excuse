#!/usr/bin/env python3
"""Late for Work Excuse — one original line, judged on its own.

Entry for the make.fun bounty "One Line Only: The Late-for-Work
Excuse Contest" (u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40).

Running this program writes the entry line to /output/entry.txt
(the ENTRY_OUTPUT_DIR environment variable may override the output
directory for local testing). The line is an original excuse invented
for this bounty — a cat, a laptop, and a resignation email nobody
meant to send — not a quote, a meme, or a stock excuse.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 my cat stepped on my laptop and emailed "
    "my boss my resignation, so I had to beg him to ignore it."
)

# Gate limits from RULES.txt: /output/entry.txt must hold 1-120 characters.
MIN_CHARS = 1
MAX_CHARS = 120


def validate_entry(text: str) -> str:
    """Check the entry against the gate before writing it.

    Raises ValueError if the text is empty/whitespace-only, longer than
    120 characters, or spans more than one line, so a bad entry fails
    loudly here instead of silently failing the sealed gate scorer.
    """
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def resolve_output_path() -> Path:
    """Resolve the entry output path from ENTRY_OUTPUT_DIR (or /output)."""
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    entry = validate_entry(ENTRY)
    out_path = resolve_output_path()
    out_path.write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
