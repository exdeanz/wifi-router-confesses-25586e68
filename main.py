"""Router confession — the first thing it says when it finally talks.

The router kept quiet through years of unthanked night shifts. Tonight
it picks the worst possible second to stop.
"""

import os
from pathlib import Path

# The grudge: what the router endured. The reveal: where it chose to die.
GRUDGE = "four years of buffering your 2 a.m. finales, unthanked, from the corner"
REVEAL = "the exact second the detective said the killer's name"


def confess(grudge, reveal):
    """Assemble the confession from its grudge and its chosen moment."""
    opening = "After " + grudge + ", I died " + reveal + ","
    closing = "so neither of us will ever know it was the\u2014"
    return " ".join([opening, closing])


def entry_path():
    """Resolve the output file, respecting MAKEFUN_OUTPUT_DIR."""
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    base.mkdir(parents=True, exist_ok=True)
    return base / "entry.txt"


if __name__ == "__main__":
    entry_path().write_text(confess(GRUDGE, REVEAL), encoding="utf-8")
