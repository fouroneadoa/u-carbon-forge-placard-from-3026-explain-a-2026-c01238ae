#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Placard from 3026 — museum wall card for a 2026 robot vacuum cleaner.

Writes one single-sentence wall card to <output>/entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys

ENTRY = (
    "Robot vacuum cleaner, 2026: a disc that mapped every room it cleaned, "
    "wedged itself under the same sofa each afternoon, and returned to its "
    "dock to recharge, having learned nothing."
)

MIN_CHARS = 1
MAX_CHARS = 280


def resolve_output_dir():
    """MAKEFUN_OUTPUT_DIR first, OUT_DIR as fallback. Never delete it."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "output"


def main():
    text = ENTRY

    # Gate: 1-280 characters, not only whitespace.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            "entry length %d outside gate [%d, %d]" % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    # Self-check: read back and require byte-identical output.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("self-check failed: written bytes differ", file=sys.stderr)
        return 1

    digest = hashlib.sha256(written).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (path, len(text), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
