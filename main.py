#!/usr/bin/env python3
"""News-image entry for make.fun competition news-image-20261127.

The entry image (entry.png, drawn by draw_image.py from the verified
world news of Friday 27 November 2026) sits beside this file. This program
copies it to the grader's output directory as entry.png.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
The grader runs it with no network in a fresh container; it only reads the
repository and writes /output/entry.png.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(OUT, "entry.png"))


if __name__ == "__main__":
    main()
    sys.exit(0)
