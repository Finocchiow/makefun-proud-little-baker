#!/usr/bin/env python3
"""Write the entry image: a tiny flour-dusted kitchen robot proudly
holding a hilariously lopsided sourdough loaf (1024x1024)."""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
