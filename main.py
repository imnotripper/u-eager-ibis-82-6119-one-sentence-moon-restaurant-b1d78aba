#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single 207-character sentence to /output/entry.txt. The sentence
is a restaurant review of the Moon, written as if the reviewer just ate
there: the sommelier's 1969 vintage is tap water in a bag, the soup must be
eaten in a spacesuit, the bill is $4,000 a kilo — and the Earthrise, free,
is the best thing on the menu.
"""

import os
import sys

ENTRY = "The sommelier recommends the 1969 vintage, which is tap water in a bag, the soup must be eaten in a spacesuit, and the bill is $4,000 a kilo \u2014 but the Earthrise is free, and it is the best thing on the menu."

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the sentence breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single sentence on one line")
    if not 1 <= len(entry) <= 240:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-240")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "1969 vintage" not in entry or "tap water in a bag" not in entry:
        raise ValueError("entry must carry the sommelier / 1969-vintage joke")
    if "spacesuit" not in entry:
        raise ValueError("entry must commit to the Moon conceit (spacesuit)")
    if "$4,000 a kilo" not in entry:
        raise ValueError("entry must carry the bill ($4,000 a kilo)")
    if "Earthrise is free" not in entry:
        raise ValueError("entry must carry the verdict (Earthrise is free)")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the sentence, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
