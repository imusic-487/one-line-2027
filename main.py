#!/usr/bin/env python3
"""One Line, 2027 — writes one sharp, bold sentence predicting Bitcoin in 2027.

Python 3.13 stdlib only, no network, deterministic.
Writes to $MAKEFUN_OUTPUT_DIR (default /output) first; repo-relative
output/ is only an OSError fallback (the grader's /bot/output is read-only).
"""

import os
from pathlib import Path

ENTRY = (
    "2027: Bitcoin breaks $200,000 while gold watches from the museum "
    "\u2014 the quantum panic was the last cheap ticket."
)


def main() -> None:
    # Gate guard: one sentence, 1-200 chars, not only whitespace.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of 1-200"
    terminators = sum(ENTRY.count(c) for c in ".!?")
    assert terminators == 1, "entry must be a single sentence"
    assert ENTRY.strip().endswith("."), "entry must end with a period"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
