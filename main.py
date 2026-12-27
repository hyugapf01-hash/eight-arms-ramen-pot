#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — make.fun entry.

Writes the square illustration (entry.png, shipped next to this file)
to the output directory: $OUTPUT_DIR if set, otherwise /output.
Standard library only.
"""

import os
import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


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

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)

    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
