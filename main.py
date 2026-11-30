#!/usr/bin/env python3
"""Rebuild the entry picture from its two base64 halves.

The picture ships as entry.png.b64.0 and entry.png.b64.1. This script
concatenates the halves, decodes the base64, checks the PNG magic
bytes, and writes the result to /output/entry.png. Deterministic:
every run writes the same bytes.
"""
import base64
import os
import sys

SEGMENTS = ["entry.png.b64.0", "entry.png.b64.1"]
TARGET = "/output/entry.png"
# PNG files always start with these 8 magic bytes; anything else means
# the halves were joined wrong or the data is corrupt.
MAGIC = b"\x89PNG\r\n\x1a\n"


def decode_entry():
    base = os.path.dirname(os.path.abspath(__file__))
    blobs = []
    for seg in SEGMENTS:
        p = os.path.join(base, seg)
        if not os.path.isfile(p):
            print("missing segment: " + seg, file=sys.stderr)
            return 1
        with open(p, "rb") as fh:
            blobs.append(fh.read())
    raw = base64.b64decode(b"".join(blobs))
    if raw[:8] != MAGIC:
        print("not a PNG file", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "wb") as fh:
        fh.write(raw)
    print("wrote %s: %d bytes" % (TARGET, len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(decode_entry())
