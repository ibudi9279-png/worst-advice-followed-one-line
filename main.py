#!/usr/bin/env python3
"""Write one confessional line about the worst advice ever followed.

Candidate selection: about ten lines were drafted and the first, generic
'follow your passion' idea was discarded as the field's obvious entry.
Saturated angles (plumber/YouTube, reply-all, wedding toast, unplugging
a fridge, crypto dip) were also dropped. The chosen line confesses rather
than defends: a brother's small dating-profile lie has already become an
irreversible $1,900 piano bought by the partner's parents, so the family
witnesses enforce it every Christmas. It closes on an identity change
with a small admitted win -- Christmas pianist, but only one song deep.
Exact cost, concrete advice, family reaction, and a short closing beat
apply the lessons recorded in build-log.md.
"""

import os
import sys

LINE = (
    "'Lie a little on your profile,' brother said; I claimed I played, "
    "her parents bought a $1,900 piano - I'm Christmas pianist, one song deep."
)


def validate(text):
    """Gate guard: 1-140 characters, non-blank, exactly one line."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    return text


def main():
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)  # no trailing newline
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
