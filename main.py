#!/usr/bin/env python3
# Cutest Kitten Picture Showdown — entry script.
# Copies the pre-generated kitten.png shipped in this repo into the
# output directory as entry.png, ready for the contest judge to score.
"""Cutest Kitten Picture Showdown entry.

Writes the pre-generated AI kitten picture (kitten.png, shipped in this
repository) to /output/entry.png for the judge.

No network, no secrets, no generation at run time: the image was produced
during the build session and is part of the repo.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "kitten.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))



if __name__ == "__main__":
    main()
