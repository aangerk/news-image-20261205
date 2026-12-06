#!/usr/bin/env python3
"""Sum up 5 December 2026's world news in one image.

Writes the entry image (a 1024x1024 PNG front page covering the day's
seven biggest stories) to /output/entry.png.

The image is held in this repository as entry.png; this program copies
it to the output path. Deterministic: no network, no randomness, no
clock. Running it twice writes the same bytes. Standard library only.
"""

import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST = "/output/entry.png"

# sha256 of entry.png, checked on every run.
EXPECTED_SHA256 = "8884e0f5a1423e36b89c570fe46c84f11dab9fc488b61cb8eb5130a934db0d49"


def main() -> None:
    with open(SOURCE, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"entry.png changed: {digest}"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    # Verify the copy itself: read back what was written and compare.
    with open(DEST, "rb") as f:
        written = f.read()
    assert hashlib.sha256(written).hexdigest() == EXPECTED_SHA256, "copy mismatch"
    print(f"wrote {DEST} ({len(written)} bytes, sha256={digest})")


if __name__ == "__main__":
    main()
