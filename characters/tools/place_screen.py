#!/usr/bin/env python3
"""Composite a designed phone-screen graphic onto the black phone screen in a still.

Usage:
  python3 place_screen.py <plate.png> <screen.png> <output.png> TLx,TLy TRx,TRy BRx,BRy BLx,BLy
                          [--glare 0.10] [--dim 0.92] [--radius 0.07]

Give the four corners of the phone's visible screen in the plate, in pixels, clockwise from top-left
(top-left, top-right, bottom-right, bottom-left, as the screen is oriented: "top" is the top of the UI).
The screen is perspective-warped into place with rounded corners, slightly dimmed to sit in the shot's
light (--dim), and given a soft diagonal glare (--glare, 0 to turn off).

For moving shots, do the same per frame in your compositing tool with a corner pin and a planar track.
"""
import argparse
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter


def coeffs(src, dst):
    # Solve the 8 perspective coefficients mapping output (dst) points back to input (src) points.
    import numpy as np  # noqa: PLC0415
    rows, rhs = [], []
    for (x, y), (u, v) in zip(dst, src):
        rows.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); rhs.append(u)
        rows.append([0, 0, 0, x, y, 1, -v * x, -v * y]); rhs.append(v)
    return np.linalg.solve(np.array(rows, float), np.array(rhs, float)).tolist()


def point(s):
    try:
        x, y = s.split(",")
        return float(x), float(y)
    except ValueError:
        sys.exit(f"Bad corner {s!r}; use X,Y")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plate"); ap.add_argument("screen"); ap.add_argument("output")
    ap.add_argument("corners", nargs=4, type=point)
    ap.add_argument("--glare", type=float, default=0.10)
    ap.add_argument("--dim", type=float, default=0.92)
    ap.add_argument("--radius", type=float, default=0.07, help="corner radius as a fraction of screen width")
    a = ap.parse_args()

    plate = Image.open(a.plate).convert("RGBA")
    scr = Image.open(a.screen).convert("RGBA")
    w, h = scr.size

    # rounded-corner mask on the flat screen, plus dimming and glare
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=int(w * a.radius), fill=255)
    rgb = scr.convert("RGB").point(lambda v: int(v * a.dim))
    if a.glare > 0:
        g = Image.new("L", (w, h), 0)
        ImageDraw.Draw(g).polygon([(0, h * 0.05), (w * 0.55, 0), (w, 0), (0, h * 0.45)], fill=int(255 * a.glare))
        g = g.filter(ImageFilter.GaussianBlur(w * 0.08))
        rgb = ImageChops.screen(rgb, Image.merge("RGB", (g, g, g)))
    flat = rgb.convert("RGBA"); flat.putalpha(mask)

    src = [(0, 0), (w, 0), (w, h), (0, h)]
    warped = flat.transform(plate.size, Image.PERSPECTIVE, coeffs(src, a.corners), Image.BICUBIC)
    # soften the edge by half a pixel so it sits in the glass
    alpha = warped.getchannel("A").filter(ImageFilter.GaussianBlur(0.6)); warped.putalpha(alpha)
    out = Image.alpha_composite(plate, warped).convert("RGB")
    out.save(a.output)
    print(f"Saved {a.output}")


if __name__ == "__main__":
    main()
