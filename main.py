"""The 2 AM Fridge Excuse -- "Vacation Mode, No Forwarding Address".

The excuse is the fridge's own confession: at 2 AM it switched
itself to Vacation Mode, so the snacks are gone because they
took the hint and checked out permanently. The joke turns on
that one smart-fridge setting -- a feature meant for an empty
house -- and on the snacks leaving like guests, without any
luggage and without a forwarding address to be reached at.
Fourteen words, one line, fridge speaking for itself.
"""

import os

# 14 words / 79 characters: inside the 15-word brief and the
# 1-100 character gate, with every word carrying the turn.
ENTRY = (
    "At 2 AM I set Vacation Mode; snacks left "
    "without luggage or forwarding address."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) < 15, len(words)
    assert 1 <= len(ENTRY) <= 100, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
