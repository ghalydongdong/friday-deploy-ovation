#!/usr/bin/env python3
"""Deploying on a Friday — original make.fun entry (86 chars, gate <= 140)."""
import os

ENTRY = "Friday deploys are fine; it's Monday's incident report that gets the standing ovation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
