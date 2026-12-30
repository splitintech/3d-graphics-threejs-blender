#!/usr/bin/env python3
"""Remove Blender's incidental PNG text metadata; preserve image chunks verbatim."""
from pathlib import Path
import struct
import sys


def strip_text_metadata(path):
    path = Path(path)
    original = path.read_bytes()
    if original[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Expected PNG")
    clean, offset = bytearray(original[:8]), 8
    while offset < len(original):
        length = struct.unpack_from(">I", original, offset)[0]
        end = offset + length + 12
        if end > len(original):
            raise ValueError("Invalid PNG chunk")
        if original[offset+4:offset+8] not in [b"tEXt", b"zTXt", b"iTXt"]:
            clean.extend(original[offset:end])
        offset = end
    path.write_bytes(clean)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        strip_text_metadata(path)
