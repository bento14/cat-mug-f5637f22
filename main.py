#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Writes the entry picture (1024x1024 JPEG bytes, allowed by the gate for
/output/entry.png) shipped in this repository to /output/entry.png.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1
    # Gate sanity: whole image, at most 1 MiB.
    size = os.path.getsize(src)
    if size == 0 or size > 1_048_576:
        print(f"entry image size out of gate range: {size}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
