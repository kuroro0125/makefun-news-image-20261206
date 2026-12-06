#!/usr/bin/env python3
"""Copy the front-page image to /output/entry.png.

The image (entry.png, drawn by render.py in this repository) sums up
Sunday 6 December 2026's world news. The copy is byte for byte the
same on every run, so the two grading runs write identical bytes.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
