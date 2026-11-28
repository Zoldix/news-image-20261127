#!/usr/bin/env python3
"""Copy entry.png into MAKEFUN_OUTPUT_DIR after validating it.

Deterministic, standard library only, no network. The entry image lives
next to this file; the output directory comes from MAKEFUN_OUTPUT_DIR
(default /output). The copy is verified byte-for-byte with SHA-256.
"""
import hashlib
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def fail(message):
    print(f"main.py: error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_png(data):
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        fail("entry.png is not a PNG file (bad signature)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(f"entry.png is {width}x{height}, expected "
             f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")


def main():
    if not SOURCE.is_file():
        fail(f"entry.png not found next to main.py ({SOURCE})")
    data = SOURCE.read_bytes()
    validate_png(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    with open(target, "wb") as f:
        f.write(data)
    copied = target.read_bytes()
    if len(copied) != len(data):
        fail(f"copy is {len(copied)} bytes, expected {len(data)}")
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        fail("SHA-256 mismatch after copy")
    print(f"entry.png validated: 1024x1024 PNG, {len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()} -> {target}")


if __name__ == "__main__":
    main()
