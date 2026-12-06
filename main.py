#!/usr/bin/env python3
"""Copy the pre-drawn 6 December 2026 world-news summary to /output/entry.png.

The image is original artwork drawn for this entry (a newspaper-style
front page: masthead with the date, a lead story, six story cards with
pictograms, an "also today" strip) and held in this repo as entry.png.
This program only copies its exact bytes, so two runs always write
byte-identical output.

Why stdlib-only: the make.fun harness runs the entry in a minimal
sandbox where third-party packages such as Pillow may not be installed.
By using only ``os`` and ``shutil`` this script runs on any stock
Python 3.8+ with no install step, no network access and no clock, so
the run is reproducible on the grader's machine exactly as it is here.
Because the image is copied byte-for-byte and never re-encoded, the
output is deterministic: every run writes exactly the same bytes, and
the SHA-256 of the output always matches the SHA-256 of ``entry.png``
in this repo.
"""
import os
import shutil

# PNG file signature: the first eight bytes of every valid PNG file.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# The competition caps an entry image at 1 MiB.
MAX_BYTES = 1 * 1024 * 1024

# Default output directory when MAKEFUN_OUTPUT_DIR is not set.
DEFAULT_OUTPUT_DIR = "/output"

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def source_path():
    """Absolute path of the pre-rendered entry image next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def validate_png(path):
    """Check that ``path`` exists, is a PNG, and is within the size cap.

    Raises SystemExit with a clear message if anything is wrong, so a
    bad source file fails loudly instead of producing a broken entry.
    """
    if not os.path.isfile(path):
        raise SystemExit(f"missing source image: {path}")
    size = os.path.getsize(path)
    if size == 0:
        raise SystemExit(f"source image is empty: {path}")
    if size > MAX_BYTES:
        raise SystemExit(
            f"source image is {size} bytes, over the {MAX_BYTES}-byte limit"
        )
    with open(path, "rb") as f:
        head = f.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise SystemExit(f"source image is not a PNG file: {path}")
    return size


def copy_entry(src, dst):
    """Copy ``src`` to ``dst`` and validate the copy before returning."""
    shutil.copyfile(src, dst)
    return validate_png(dst)


def main():
    src = source_path()
    # Validate the source before doing any work, so a broken image is
    # caught before an output directory is even created.
    validate_png(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, OUTPUT_NAME)
    size = copy_entry(src, dst)
    print("wrote", dst, size, "bytes (validated PNG, within 1 MiB limit)")


if __name__ == "__main__":
    main()
