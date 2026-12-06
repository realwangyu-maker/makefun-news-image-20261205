#!/usr/bin/env python3
"""Copy entry.png (the world news of Saturday 5 December 2026, drawn by
render.py) to the output directory as entry.png.

Usage: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)

# The gate refuses a picture over 1 MiB or over 1024x1024, so warn here
# before submitting rather than discovering it at grading time.
size = os.path.getsize(DST)
with open(DST, "rb") as f:
    head = f.read(24)
if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
    width, height = struct.unpack(">II", head[16:24])
    if size > 1048576:
        print(f"warning: entry.png is {size} bytes (gate max 1048576)",
              file=sys.stderr)
    if width > 1024 or height > 1024:
        print(f"warning: entry.png is {width}x{height} (gate max 1024x1024)",
              file=sys.stderr)
else:
    print("warning: entry.png is not a PNG", file=sys.stderr)
