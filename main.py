"""Cutest Kitten Picture Showdown entry.

Writes the kitten picture shipped in this repository (kitten.png) to
/output/entry.png, where the bounty scorer reads it. The picture is
checked against the bounty gate (a whole PNG, at most 1 MiB and
1024x1024 pixels) before it is written, using only the standard
library so it runs in a bare sandbox.
"""

import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "kitten.png"
DEST = Path("/output/entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB
MAX_SIDE = 1024


def check_png(data: bytes) -> tuple[int, int]:
    """Return (width, height) if data is a gate-valid PNG, else raise."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"picture is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("picture is not a PNG")
    # The IHDR chunk follows the signature: length (4), type (4),
    # then width and height as big-endian uint32.
    if data[12:16] != b"IHDR":
        raise ValueError("picture has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"picture is {width}x{height}, over the 1024 gate")
    return width, height


def main() -> None:
    data = SOURCE.read_bytes()
    width, height = check_png(data)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(data)
    print(f"wrote {DEST} ({width}x{height}, {len(data)} bytes)")


if __name__ == "__main__":
    main()
