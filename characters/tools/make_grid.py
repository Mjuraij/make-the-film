#!/usr/bin/env python3
"""Assemble numbered reference panels into a clean grid (no text is added).

Usage:
  python3 make_grid.py <folder> <output.png> [--cols 3] [--rows 2] [--aspect 4:5]
                       [--fit crop|pad] [--panel-width 1200] [--gutter 24]

The folder must hold one image per panel, named 1_<name> ... N_<name> (png, jpg, jpeg, webp),
where N = cols x rows. Every panel becomes the same size:
  --fit crop  centre-crops each image to the aspect (default; for matching portraits)
  --fit pad   scales each image to fit and fills the rest with the studio grey, so nothing
              is cut off (for full-body turnarounds, where feet and head must stay in frame)
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageOps

GREY = (128, 128, 128)
EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def find_panels(folder: Path, n: int):
    panels = []
    for i in range(1, n + 1):
        hits = sorted(p for p in folder.iterdir() if p.name.startswith(f"{i}_") and p.suffix.lower() in EXTS)
        if not hits:
            sys.exit(f"Missing panel {i}: expected a file named {i}_<name>.png/.jpg in {folder}")
        if len(hits) > 1:
            sys.exit(f"More than one file for panel {i}: {', '.join(h.name for h in hits)}")
        panels.append(hits[0])
    return panels


def parse_aspect(s: str):
    try:
        w, h = (float(x) for x in s.split(":"))
        assert w > 0 and h > 0
        return w, h
    except Exception:
        sys.exit(f"Bad --aspect {s!r}; use W:H, for example 4:5 or 2:3")


def pad_colour(img: Image.Image):
    # Use the image's own corner colour so the padding blends with its studio background.
    w, h = img.size
    px = [img.getpixel(p) for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
    return tuple(sum(c[i] for c in px) // 4 for i in range(3))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--cols", type=int, default=3)
    ap.add_argument("--rows", type=int, default=2)
    ap.add_argument("--aspect", default="4:5")
    ap.add_argument("--fit", choices=["crop", "pad"], default="crop")
    ap.add_argument("--panel-width", type=int, default=1200)
    ap.add_argument("--gutter", type=int, default=24)
    a = ap.parse_args()

    aw, ah = parse_aspect(a.aspect)
    pw = a.panel_width
    ph = round(pw * ah / aw)
    g = a.gutter
    sheet = Image.new("RGB", (a.cols * pw + (a.cols + 1) * g, a.rows * ph + (a.rows + 1) * g), GREY)

    for idx, path in enumerate(find_panels(a.folder, a.cols * a.rows)):
        img = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
        if a.fit == "crop":
            img = ImageOps.fit(img, (pw, ph), Image.LANCZOS, centering=(0.5, 0.5))
        else:
            img = ImageOps.pad(img, (pw, ph), Image.LANCZOS, color=pad_colour(img), centering=(0.5, 0.5))
        r, c = divmod(idx, a.cols)
        sheet.paste(img, (g + c * (pw + g), g + r * (ph + g)))

    sheet.save(a.output)
    print(f"Saved {a.output} ({sheet.width} x {sheet.height})")


if __name__ == "__main__":
    main()
