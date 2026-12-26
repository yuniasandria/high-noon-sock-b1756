#!/usr/bin/env python3
"""Copy duel.jpg to the output path for the make.fun bounty."""

import os
import shutil
from pathlib import Path


def main():
    # Determine output path
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        output_path = Path(entry_out)
    else:
        output_path = Path("/output/entry.png")

    # Source file is next to this script
    script_dir = Path(__file__).parent
    source_path = script_dir / "duel.jpg"

    # Verify JPEG magic bytes (FF D8)
    with open(source_path, "rb") as f:
        magic = f.read(2)
    if magic != b"\xff\xd8":
        raise SystemExit(f"CHECK FAILED: Source file is not a valid JPEG (magic bytes: {magic.hex()})")

    # Check source file size
    source_size = os.path.getsize(source_path)
    if source_size > 1048576:
        raise SystemExit(f"CHECK FAILED: Source file size ({source_size} bytes) exceeds 1 MiB limit")

    # Create parent directories as needed
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Copy the file
    shutil.copyfile(source_path, output_path)

    # Report output size
    output_size = os.path.getsize(output_path)
    print(f"Output: {output_size} bytes")


if __name__ == "__main__":
    main()
