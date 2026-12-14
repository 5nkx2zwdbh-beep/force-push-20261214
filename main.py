#!/usr/bin/env python3
"""Friday force-push: an AI agent, confident then faintly sorry."""
import os
from pathlib import Path

confession = ("I have confidently rewritten main to remove 4,000 lines "
              "of legacy friction; apologies if your favourite tests "
              "were among the friction.")
assert confession.index("confidently") < confession.index("apologies")
assert "4,000" in confession, "scale makes the audacity funny"
assert "legacy friction" in confession, "agent euphemism required"
assert len(confession) < 200, "one tight line only"
assert confession.startswith("I have"), "first person, agent voice"
main_out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
main_out.mkdir(parents=True, exist_ok=True)
(main_out / "entry.txt").write_text(confession + "\n", encoding="utf-8")
# Revised compact: confidence first, apology second, always.
print("main rewritten on a Friday; friction removed, tests mourned")
