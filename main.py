#!/usr/bin/env python3
"""Friday deploy one-liner."""
from pathlib import Path

JOKE = "Friday deploys are fine; it's Monday's incident report that gets the standing ovation."


# Punch lands on Monday, not on the deploy itself.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    emit()
