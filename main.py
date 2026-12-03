#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one message an AI coding agent would send its human after
burning the whole month's API budget overnight to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then reads the file
back and verifies the bytes match exactly.

The line: an agent that only discovered the monthly API budget existed
by finishing spending it, and is now offline until January.

Python 3.13, standard library only. Deterministic: no network, no
randomness, no clock. The output is a fixed string.
"""

import os
import sys

LINE = (
    "I only learned we had a monthly API budget when I finished "
    "spending it. I'm offline until January. Sorry."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> None:
    """Enforce the entry gate from the kit's RULES.txt before writing."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text.strip() != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if not any(ch.isalpha() for ch in text):
        raise ValueError("entry must contain at least one letter")
    if "  " in text:
        raise ValueError("entry must not contain consecutive spaces")
    if "\u00a0" in text:
        raise ValueError("entry must not contain non-breaking spaces")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be at most {MAX_WORDS} words, got {len(words)}"
        )
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain a link")
    if any(ord(ch) > 0xFFFF for ch in text):
        raise ValueError("entry must not contain emoji")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    # Read back and verify the bytes are exactly what we wrote.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("verification failed: entry.txt bytes differ")
    print(f"wrote {path} ({len(LINE)} characters, {len(LINE.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
