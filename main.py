#!/usr/bin/env python3
"""Validate and copy the make.fun entry image."""

import os
import struct
from pathlib import Path


MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    source = Path(__file__).resolve().parent / "asset.png"
    destination = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.png")

    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"PNG exceeds {MAX_BYTES} bytes")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("asset.png does not have a valid PNG signature")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("asset.png is missing a valid IHDR chunk")

    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0 or width > 1024 or height > 1024:
        raise ValueError(f"PNG dimensions must be between 1x1 and 1024x1024 (got {width}x{height})")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)


if __name__ == "__main__":
    main()
