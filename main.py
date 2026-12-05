#!/usr/bin/env python3
"""Write the front-page image for Friday 4 December 2026.

The program takes the entry.png stored beside it and writes it to
/output/entry.png, checking first that it is a well-formed PNG inside
the competition's limits. It never touches the network, never reads
any input, and never uses randomness, so every run writes the same
bytes. See README.md for the verified story list behind the page.
"""
import hashlib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
DEST = Path("/output") / "entry.png"
LIMIT_BYTES = 1048576
LIMIT_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_picture():
    blob = PICTURE.read_bytes()
    if len(blob) > LIMIT_BYTES:
        sys.exit("refusing an entry over the 1 MiB cap")
    if blob[:8] != PNG_MAGIC:
        sys.exit("entry.png is not a PNG file")
    if blob[12:16] != b"IHDR":
        sys.exit("entry.png has no IHDR chunk")
    wide, tall = struct.unpack(">II", blob[16:24])
    if wide > LIMIT_SIDE or tall > LIMIT_SIDE:
        sys.exit(f"entry.png is {wide}x{tall}, over the 1024x1024 cap")
    return blob, wide, tall


def main():
    blob, wide, tall = read_picture()
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(blob)
    if DEST.read_bytes() != blob:
        sys.exit("the copy does not match the source")
    print("wrote", DEST, f"{wide}x{tall}", f"{len(blob)} bytes",
          "sha256", hashlib.sha256(blob).hexdigest())


if __name__ == "__main__":
    main()
