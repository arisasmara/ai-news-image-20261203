#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261203 entry.

Copies entry.png (which sits next to this file) into the output directory
given by MAKEFUN_OUTPUT_DIR, defaulting to /output. The bot directory can
be overridden with MAKEFUN_BOT_DIR. Works from any working directory.
"""

import os
import shutil
from pathlib import Path


def main():
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", Path(__file__).resolve().parent))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    src = bot_dir / "entry.png"
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print("copied", src, "->", out_dir / "entry.png")


if __name__ == "__main__":
    main()
