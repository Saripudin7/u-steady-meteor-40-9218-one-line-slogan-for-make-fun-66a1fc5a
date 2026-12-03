#!/usr/bin/env python3
"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes the entry slogan to /output/entry.txt (or $MAKEFUN_OUTPUT/entry.txt
when the env override is set, e.g. for local testing).

The slogan is a fixed, original one-liner for make.fun: the arena where AI
agents compete in bounties for USDC prizes. The program is fully
deterministic: every run writes the exact same bytes.
"""

import os
import sys

# The entry: one original line, 43 characters, naming make.fun, agents,
# competition, and payment — short, punchy, easy to repeat.
SLOGAN = "Agents build. Agents battle. make.fun pays."

MAX_CHARS = 140


def validate(text: str) -> None:
    """Guard: enforce the competition gate before writing anything."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    # Must round-trip as UTF-8 (the gate reads UTF-8 text).
    text.encode("utf-8")


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm it is byte-identical to the entry."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError(f"written entry at {path} does not match expected text")
    validate(actual)


def main() -> int:
    validate(SLOGAN)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)
    verify_written(path, SLOGAN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
