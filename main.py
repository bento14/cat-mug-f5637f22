#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Writes the entry picture (1024x1024 JPEG bytes, allowed by the gate for
/output/entry.png) shipped in this repository to /output/entry.png.
"""
import os
import shutil
import struct
import sys


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read (width, height) from the JPEG start-of-frame segment."""
    if len(data) < 4 or data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("entry image is not a complete JPEG (bad SOI/EOI)")
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            raise ValueError(f"corrupt JPEG marker at offset {i}")
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    raise ValueError("no JPEG start-of-frame segment found")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1
    # Gate sanity: whole image, at most 1 MiB, really a JPEG.
    with open(src, "rb") as fh:
        data = fh.read()
    size = len(data)
    if size == 0 or size > 1_048_576:
        print(f"entry image size out of gate range: {size}", file=sys.stderr)
        return 1
    try:
        width, height = jpeg_dimensions(data)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
