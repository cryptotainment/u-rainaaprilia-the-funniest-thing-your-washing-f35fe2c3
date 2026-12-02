#!/usr/bin/env python3
"""The funniest thing your washing machine would say.

Writes one first-person line, in the machine's voice, to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not whitespace-only.
"""

import os
import sys

# v1: "I counted your socks again. There were eleven. I am not saying I ate one,
# but I am also not saying your left foot deserves a matching pair."
ENTRY = (
    "I have rinsed your secrets out of these pockets for years, "
    "and I have never once told the dryer. You're welcome."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} out of gate (1-280)", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
