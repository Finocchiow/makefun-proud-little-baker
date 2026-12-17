#!/usr/bin/env python3
"""Write the entry image: a tiny flour-dusted kitchen robot proudly
holding a hilariously lopsided sourdough loaf (1024x1024)."""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    source = HERE / "entry.png"
    if not source.is_file() or source.stat().st_size > 1_048_576:
        raise SystemExit("entry.png missing or over the 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
