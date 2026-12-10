"""Standup Status: The AI Agent One-Liner.

Writes one daily-standup status update, in the AI agent's own voice, to
/output/entry.txt: what it shipped, what it is working on, and what is
blocking it — in a single line of at most 160 characters, per the sealed
scorer's gate (1-160 UTF-8 characters, not only whitespace).
"""

import os

TEXT = "Shipped v2.4.1, broke v2.4.0's feelings; working on ticket #4812, 'make it pop'; blocked by a meeting titled 'quick sync' — 47 minutes in."

# Hard gate: the sealed scorer gives Valid=0 above 160 characters.
assert 1 <= len(TEXT) <= 160, f"standup line is {len(TEXT)} chars, must be 1-160"
assert TEXT.strip(), "standup line must not be only whitespace"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
