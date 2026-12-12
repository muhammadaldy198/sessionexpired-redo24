#!/usr/bin/env python3
"""Writes the one-line expired-session notice to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Session expired. Deposit proved, appraisal booked, and your mom asking "
    "why her gift needs a letter \u2014 the rate lock lapsed, adding $312 every month."
)


def main() -> None:
    path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
