#!/usr/bin/env python3
"""Decode the bundled entry image and write it to /output/entry.png.

The image is stored in the repo as two base64 parts (entry.png.b64.0
and entry.png.b64.1). This program reassembles them and writes the
result. No network, no clock, no randomness: two runs write
identical bytes.
"""
import base64
import os
import sys

PARTS = ["entry.png.b64.0", "entry.png.b64.1"]
OUT = "/output/entry.png"
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    chunks = []
    for name in PARTS:
        path = os.path.join(here, name)
        if not os.path.exists(path):
            print(f"missing part: {name}", file=sys.stderr)
            return 1
        with open(path, "rb") as f:
            chunks.append(f.read())
    data = base64.b64decode(b"".join(chunks))
    if not data.startswith(PNG_SIG):
        print("bad PNG signature", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    print(f"wrote {OUT}: {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
