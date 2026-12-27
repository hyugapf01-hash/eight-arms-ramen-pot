#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — make.fun entry.

Writes the square illustration (entry.png, shipped next to this file)
to the output directory: $OUTPUT_DIR if set, otherwise /output.
Standard library only.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path: Path) -> tuple[int, int]:
    """Read width/height from the PNG IHDR chunk (bytes 16..24)."""
    with path.open("rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    if not source.is_file():
        print(f"error: {source} not found", file=sys.stderr)
        return 1

    with source.open("rb") as fh:
        signature = fh.read(len(PNG_SIGNATURE))
    if signature != PNG_SIGNATURE:
        print(f"error: {source} is not a valid PNG file", file=sys.stderr)
        return 1

    try:
        width, height = png_dimensions(source)
    except ValueError as exc:
        print(f"error: {source}: {exc}", file=sys.stderr)
        return 1
    if width != height:
        print(f"error: illustration must be square, got {width}x{height}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)

    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
