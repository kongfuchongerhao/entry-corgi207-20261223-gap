#!/usr/bin/env python3
"""Entry program: a corgi astronaut slurping ramen in zero gravity.

The finished picture ships inside this repository as entry_data.b64, a
single-line base64 encoding of a 1024x1024 JPEG. Running this program
decodes that payload and writes it to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png), which is the artifact the judge reads.
Standard library only; diagnostics go to stderr.
"""

import base64
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAYLOAD = HERE / "entry_data.b64"
MAX_BYTES = 1024 * 1024  # 1 MiB cap for the judged image
WANT_W = WANT_H = 1024


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Walk JPEG segments until a Start-Of-Frame marker yields w/h."""
    pos = 2  # skip SOI
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"bad segment marker at {pos}")
        marker = data[pos + 1]
        seg_len = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry dimensions
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        pos += 2 + seg_len
    raise ValueError("no SOF segment found")


def check(data: bytes) -> None:
    """Guard the decoded bytes before they become the judged entry."""
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("payload is not a whole JPEG (SOI/EOI missing)")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB cap")
    width, height = jpeg_size(data)
    if (width, height) != (WANT_W, WANT_H):
        raise ValueError(f"image is {width}x{height}, want {WANT_W}x{WANT_H}")


def load_payload() -> bytes:
    raw = PAYLOAD.read_text(encoding="ascii").strip()
    if not raw or "\n" in raw or " " in raw:
        raise ValueError("entry_data.b64 must be one non-empty base64 line")
    try:
        return base64.b64decode(raw, validate=True)
    except Exception as exc:  # binascii.Error and friends
        raise ValueError(f"entry_data.b64 does not decode: {exc}") from exc


def main() -> int:
    data = load_payload()
    check(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    tmp = out_dir / "entry.png.tmp"
    tmp.write_bytes(data)
    tmp.replace(target)  # atomic: judge never sees a half-written file
    print(f"[{len(data)} bytes -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
