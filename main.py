#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry.

Reads kitten.jpg next to this file, copies it byte-for-byte to
/output/entry.png, then validates the bounty gate itself:

  * JPEG SOI magic (FF D8)
  * dimensions read from the SOF marker
  * file size at most 1 MiB (1,048,576 bytes)
  * neither side over 1024 px
  * marker trace all the way to EOI (FF D9), proving the file is whole

Pure standard library. Exits non-zero with a clear message on any failure.
"""

import hashlib
import os
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "kitten.jpg")
DST = "/output/entry.png"

# Markers with no length field (standalone).
NO_LENGTH = {0x01, 0xD8, 0xD9} | set(range(0xD0, 0xD8))
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    sys.exit(1)


def trace_markers(data):
    """Walk JPEG markers from SOI until EOI.

    Returns (width, height, markers_seen) where markers_seen is a list of
    (name, offset) pairs. Raises ValueError on a malformed structure.
    """
    if len(data) < 2 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("missing JPEG SOI magic (FF D8)")

    markers = [("SOI", 0)]
    width = height = None
    pos = 2

    while pos < len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"expected marker prefix 0xFF at offset {pos}, "
                             f"got 0x{data[pos]:02X}")
        # Skip fill bytes (0xFF padding).
        while pos < len(data) and data[pos] == 0xFF:
            pos += 1
        if pos >= len(data):
            raise ValueError("truncated file: ran out of bytes inside a marker")
        marker = data[pos]
        pos += 1

        if marker == 0xD9:  # EOI
            markers.append(("EOI", pos - 2))
            return width, height, markers

        if marker in NO_LENGTH:
            markers.append((f"RST{marker - 0xD0}" if 0xD0 <= marker <= 0xD7
                            else f"0xFF{marker:02X}", pos - 2))
            continue

        if pos + 2 > len(data):
            raise ValueError(f"truncated length for marker 0xFF{marker:02X}")
        length = (data[pos] << 8) | data[pos + 1]
        if length < 2 or pos + length > len(data):
            raise ValueError(f"bad segment length {length} for marker "
                             f"0xFF{marker:02X} at offset {pos - 2}")

        if marker in SOF_MARKERS:
            if length < 7:
                raise ValueError("SOF segment too short for dimensions")
            precision = data[pos + 2]
            height = (data[pos + 3] << 8) | data[pos + 4]
            width = (data[pos + 5] << 8) | data[pos + 6]
            markers.append((f"SOF{marker - 0xC0} ({width}x{height}, "
                            f"precision {precision})", pos - 2))
        else:
            markers.append((f"0xFF{marker:02X}", pos - 2))

        pos += length

        if marker == 0xDA:  # SOS: entropy-coded data follows; scan for EOI.
            while pos < len(data) - 1:
                if data[pos] == 0xFF:
                    nxt = data[pos + 1]
                    if nxt == 0x00:  # stuffed byte, not a marker
                        pos += 2
                        continue
                    if 0xD0 <= nxt <= 0xD7:  # restart marker, keep scanning
                        pos += 2
                        continue
                    if nxt == 0xD9:  # EOI
                        markers.append(("EOI", pos))
                        return width, height, markers
                    raise ValueError(
                        f"unexpected marker 0xFF{nxt:02X} inside scan data "
                        f"at offset {pos}")
                pos += 1
            raise ValueError("no EOI (FF D9) found in scan data")

    raise ValueError("reached end of file without EOI (FF D9)")


def main():
    if not os.path.isfile(SRC):
        fail(f"source image not found: {SRC}")

    with open(SRC, "rb") as f:
        data = f.read()

    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"source : {SRC}")
    print(f"output : {DST}")
    print(f"bytes  : {len(data)}")
    print(f"sha256 : {digest}")

    # --- gate validation ---
    if len(data) > MAX_BYTES:
        fail(f"file too large: {len(data)} bytes > {MAX_BYTES} (1 MiB)")

    try:
        width, height, markers = trace_markers(data)
    except ValueError as exc:
        fail(f"JPEG structure invalid: {exc}")

    print("markers:")
    for name, offset in markers:
        print(f"  0x{offset:06X}  {name}")

    if width is None or height is None:
        fail("no SOF marker found: dimensions unknown")
    print(f"size   : {width}x{height}")

    if width > MAX_SIDE or height > MAX_SIDE:
        fail(f"dimensions {width}x{height} exceed {MAX_SIDE}x{MAX_SIDE}")

    print("OK: entry.png is a whole JPEG inside the bounty gate "
          f"({width}x{height}, {len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
