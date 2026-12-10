#!/usr/bin/env python3
"""Assemble six expression panels into a clean 3 x 2 reference grid.

Usage: python3 make_grid.py <folder> <output.png> [--panel-width 1200] [--gutter 24]

The folder must hold six images whose names start with 1_ to 6_ (any extension).
Each panel is centre-cropped to 4:5 and resized to the same size. No text is added.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageOps

GREY = (128, 128, 128)
EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def find_panels(folder: Path):
    panels = []
    for i in range(1, 7):
        hits = sorted(p for p in folder.iterdir() if p.name.startswith(f"{i}_") and p.suffix.lower() in EXTS)
        if not hits:
            sys.exit(f"Missing panel {i}: expected a file named {i}_<name>.png/.jpg in {folder}")
        if len(hits) > 1:
            sys.exit(f"More than one file for panel {i}: {', '.join(h.name for h in hits)}")
        panels.append(hits[0])
    return panels


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--panel-width", type=int, default=1200)
    ap.add_argument("--gutter", type=int, default=24)
    a = ap.parse_args()

    pw = a.panel_width
    ph = pw * 5 // 4
    g = a.gutter
    cols, rows = 3, 2
    sheet = Image.new("RGB", (cols * pw + (cols + 1) * g, rows * ph + (rows + 1) * g), GREY)

    for idx, path in enumerate(find_panels(a.folder)):
        img = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        img = ImageOps.fit(img, (pw, ph), Image.LANCZOS, centering=(0.5, 0.5))
        r, c = divmod(idx, cols)
        sheet.paste(img, (g + c * (pw + g), g + r * (ph + g)))

    sheet.save(a.output)
    print(f"Saved {a.output} ({sheet.width} x {sheet.height})")


if __name__ == "__main__":
    main()
