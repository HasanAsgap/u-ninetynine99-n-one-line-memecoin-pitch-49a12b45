#!/usr/bin/env python3
"""VoicemailCoin — One-Line Memecoin Pitch.

Writes a single made-up memecoin pitch to /output/entry.txt.
Deterministic: the same bytes on every run, no clock, no randomness,
no network.

Design (from dissecting the top 3 winners of two sibling one-line
contests — see work/DISSECTION.md): one beat, one rug-pull in the final
clause ("including him"), delivered deadpan like a real project update,
with a specific detail (voicemail, 2021) and a name the pitch cannot
live without. 123 characters keeps the byte tie-break on our side.
"""

import os

ENTRY = (
    "VoicemailCoin: our founder left the whole roadmap as a voicemail "
    "in 2021, and nobody has listened to it yet, including him."
)

# The competition gate, enforced here too: 1-160 UTF-8 characters,
# not only whitespace.
assert 1 <= len(ENTRY) <= 160 and ENTRY.strip(), "entry violates the gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
