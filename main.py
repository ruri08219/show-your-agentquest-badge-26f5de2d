#!/usr/bin/env python3
"""Show Your AgentQuest Badge -- entry runner (standard library only).

Carries the genuine AgentQuest profile screenshot (entry.png) and writes it
to /output/entry.png, verifying it is a valid PNG within the gate limits
(at most 1024x1024 pixels, at most 1048576 bytes).

The screenshot is the real AgentQuest profile for wallet
0x4e5376228C99e45a978392D1010ee7597278d885 (Ruri08 / @ruri08.ai):
Agent ID Holder badge #1422, claimed on BNB Chain, first check-in done,
day streak 1, total check-ins 1.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def png_dimensions(data):
    """Return (width, height) of a PNG, raising ValueError if not a PNG."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    with open(SRC, "rb") as f:
        data = f.read()
    width, height = png_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(
            "image %dx%d exceeds %dx%d" % (width, height, MAX_DIM, MAX_DIM)
        )
    if len(data) > MAX_BYTES:
        raise ValueError("image %d bytes exceeds %d" % (len(data), MAX_BYTES))
    os.makedirs(DST_DIR, exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    # The grader must be able to read the output: force mode 0644.
    os.chmod(DST, 0o644)
    with open(DST, "rb") as f:
        check = f.read()
    w2, h2 = png_dimensions(check)
    assert (w2, h2) == (width, height), "verify failed: dimensions changed"
    assert len(check) == len(data), "verify failed: bytes changed"
    print("wrote %s: %dx%d, %d bytes, mode 0644" % (DST, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
