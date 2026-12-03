#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261203 entry.

Copies the entry image held beside this file into the output directory:
MAKEFUN_OUTPUT_DIR when set, else /output. Standard library only, no
network, deterministic: it writes the same bytes on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
