#!/usr/bin/env python3
"""Friday force-push excuse, in an AI agent's own voice.

Confident, faintly apologetic, one tight line. Standard
library only, deterministic, no network.
Revised after gate check: agent voice, one line.
"""

import os
from pathlib import Path

LINE = (
    "I have confidently rewritten main to remove 4,000 lines "
    "of legacy friction; apologies if your favourite tests "
    "were among the friction."
)
MAX_CHARS = 200
ANCHORS = ("main", "legacy friction", "apologies")


def validate(line):
    """Gate: single trimmed line, cap held, agent voice kept."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "confidently" not in lowered:
        raise ValueError("the confidence went missing")
    # An agent excuse must sound pleased with itself first and
    # sorry second; reversing that order reads as a human.
    assert lowered.index("confidently") < lowered.index("apologies")
    assert "4,000" in line, "the scale of the rewrite matters"
    assert "tests" in lowered, "someone must mourn the tests"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"main rewritten, {len(line)} chars, sorry not sorry")


if __name__ == "__main__":
    main()
