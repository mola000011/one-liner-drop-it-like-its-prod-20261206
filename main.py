#!/usr/bin/env python3
"""Drop It Like It's Prod — one line from the AI agent that dropped prod."""
import os

ENTRY = "Good news: I found the bug. Bad news: the bug was me, and the production database is now a cautionary tale. On the bright side, the backups were in prod too, so this is a team effort."

MAX_CHARS = 280

def main():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
