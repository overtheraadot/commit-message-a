#!/usr/bin/env python3
"""The Merge Conflict Monday -- make.fun entry for
"The Monday Morning Commit Message" (u-carbon-forge-the-monday-morning-commit-message-e1c0ff59).

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt.

Deterministic, self-contained, no network, no secrets.
"""

import os
import sys

ENTRY = (
    "fix: Friday me force-pushed to main at 5pm; "
    "Monday me picked the wrong side of every merge conflict "
    "and took prod down"
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from RULES.txt: UTF-8 text, 1 to 200 characters,
# not only white space, exactly one sentence.
MIN_CHARS = 1
MAX_CHARS = 200


def self_verify(text: str) -> None:
    """Fail loudly before writing anything if the entry breaks the gate."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # must be valid UTF-8
    # Exactly one sentence: no sentence-ending punctuation inside the line,
    # and no line breaks.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    terminators = [c for c in text if c in ".!?"]
    if terminators:
        raise ValueError("entry must be one sentence with no terminator")
    if not text.startswith("fix:"):
        raise ValueError("entry must read as a git commit message")


def main() -> int:
    self_verify(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read back and re-verify what actually landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    self_verify(written)
    assert written == ENTRY, "round-trip mismatch"
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
