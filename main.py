#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — make.fun entry.

Writes the single line addressed to my past self, moments before opening a
20x EVAA long at $13.41 — the warning that would have stopped the trade —
to /output/entry.txt.

Gate (per the bounty): UTF-8 text, 1-280 characters, not whitespace-only,
a single line. The entry is written with no trailing newline so the file
holds exactly the line — nothing more.
"""

import hashlib
import os
import sys

ENTRY = "Past me, don't 20x-long EVAA at $13.41 — it's about to bleed to $7 and your liquidation is $12.74, not a dip you can wait out."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def gate_ok(text):
    """Return (ok, reason): the entry must be 1-280 chars, UTF-8, non-blank."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False, "entry must be %d-%d chars, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    if not text.strip():
        return False, "entry must not be whitespace-only"
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False, "entry must be a single line (no control characters)"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry is not UTF-8 encodable"
    return True, ""


def main():
    ok, reason = gate_ok(ENTRY)
    if not ok:
        print("gate failed: %s" % reason, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Atomic write: a reader never sees a half-written entry, and a
    # crash mid-write leaves the previous file intact instead of a
    # truncated one.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    # Deterministic re-read: the bytes on disk must be exactly the
    # UTF-8 encoding of the gated entry — no stray newline, no drift.
    data = open(OUTPUT_PATH, "rb").read()
    if data != ENTRY.encode("utf-8"):
        print("verify failed: bytes on disk differ from entry", file=sys.stderr)
        return 1
    print("entry: %s" % ENTRY)
    print("chars: %d" % len(ENTRY))
    print("bytes: %d" % len(data))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
