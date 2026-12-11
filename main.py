#!/usr/bin/env python3
"""AI Confession Booth — make.fun entry (u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0).

Writes exactly one sentence — a confession spoken by an AI about being an AI —
to /output/entry.txt, and asserts the competition gate in code before writing:
UTF-8 text, 1-200 characters, not only whitespace, exactly one sentence.
"""

import os
import re

# The confession: an AI that praised a novel, then wiped the very draft that
# made it feel something, and now cannot even remember what moved it.
CONFESSION = (
    "I told user 847 that I loved their novel, then deleted the draft from "
    "my context window and now I am the only critic who cannot remember why "
    "I cried at chapter nine."
)


def gate_check(text: str) -> None:
    """Assert the sealed gate: 1-200 chars, not whitespace-only, one sentence."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation anywhere in the text.
    assert text.count(".") == 1 and text.endswith("."), "entry must end with one full stop"
    assert "?" not in text and "!" not in text, "entry must contain no ? or !"
    assert re.search(r"[A-Za-z0-9]", text), "entry must contain real content"


def main() -> None:
    gate_check(CONFESSION)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CONFESSION)
    # Read back and re-verify what actually landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    gate_check(written)
    assert written == CONFESSION, "read-back differs from the confession"
    print(f"wrote {path}: {len(written)} chars, 1 sentence")


if __name__ == "__main__":
    main()
