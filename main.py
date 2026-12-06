#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single 207-character sentence to /output/entry.txt. The sentence
is a restaurant review of the Moon, written as if the reviewer just ate
there: the sommelier's 1969 vintage is tap water in a bag, the soup must be
eaten in a spacesuit, the bill is $4,000 a kilo — and the Earthrise, free,
is the best thing on the menu.
"""

import argparse
import os
import sys

ENTRY = "The sommelier recommends the 1969 vintage, which is tap water in a bag, the soup must be eaten in a spacesuit, and the bill is $4,000 a kilo \u2014 but the Earthrise is free, and it is the best thing on the menu."

DEFAULT_OUTPUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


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


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the Moon restaurant review to a file.")
    parser.add_argument("--output", default=DEFAULT_OUTPUT,
                        help="path to write entry.txt to (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)")
    args = parser.parse_args(argv)
    output_path = args.output
    self_check(ENTRY)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the sentence, byte for byte.
    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError(f"verification failed: {output_path} does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {output_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
