#!/usr/bin/env python3
"""news-image-20261125 entry (b74, numbers variant).

Stdlib-only: copies the pre-rendered front page (entry.png, drawn at build
time by gen.py with PIL) into the grader's output directory. The grader runs
with the standard library only and no network, so this program imports
nothing beyond os and shutil and reads nothing outside its own repository.
"""
import os
import shutil

SRC_NAME = "entry.png"
DST_NAME = "entry.png"
# The image is 1024x1024, 240928 bytes at build time; the copy must be
# byte-identical on both grader runs, so no re-encoding happens here.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, DST_NAME)
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
