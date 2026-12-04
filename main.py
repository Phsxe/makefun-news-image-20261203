#!/usr/bin/env python3
"""Copy the pre-rendered front page into the output directory.

The judge runs a vanilla Python image with only the standard library,
so this program imports nothing but os and shutil. It copies entry.png
from beside this file into $MAKEFUN_OUTPUT_DIR, or into out/ beside
this file when that variable is not set. The copy is byte-for-byte, so
repeated runs always write identical output. No network, no fonts,
no third-party imports: the image is pre-rendered and shipped in the repo.
The copy goes through a temporary file renamed into place, so a reader
never sees a partial image, and a missing entry.png fails loudly.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png not found beside main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(HERE, "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    tmp = dest + ".tmp"
    shutil.copyfile(SRC, tmp)
    os.replace(tmp, dest)


if __name__ == "__main__":
    main()
