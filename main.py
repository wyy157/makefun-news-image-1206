"""Copies the pre-built newspaper front page for 6 December 2026
to /output/entry.png.

The image is a 1024x1024 PNG front page of 'The Herald' dated
Sunday, 6 December 2026, summing up six of the day's major world
stories: the F-16 down over the Strait of Hormuz with five oil
tankers ablaze, the Saudi-led coalition shooting down a Houthi
missile bound for Riyadh, the Fort Hood shooter executed by firing
squad, the expressway tunnel fire in eastern China that killed 26,
the Reko Diq mine attack in Pakistan, and Trump's foreign-policy
speech at the Reagan Library. The program only copies the image
and validates it: real PNG bytes, at most 1 MiB, at most 1024x1024.
"""

import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST = Path("/output/entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def validate_png(data: bytes) -> tuple[int, int]:
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a real PNG (bad signature)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    width, height = validate_png(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    copied = DEST.stat().st_size
    if copied != len(data):
        raise ValueError(f"copy mismatch: wrote {copied} bytes, expected {len(data)}")
    print(f"Wrote {DEST} ({width}x{height}, {len(data)} bytes)")


if __name__ == "__main__":
    main()
