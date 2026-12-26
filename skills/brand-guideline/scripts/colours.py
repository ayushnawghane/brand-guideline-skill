#!/usr/bin/env python3
"""Moodboard colours and WCAG contrast.

  colours.py extract IMAGE [IMAGE ...] [--n 8]
  colours.py contrast FG BG [FG BG ...]
"""
import re
import sys


def rgb(value):
    h = value.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        sys.exit(f"Not a HEX colour: {value}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def luminance(c):
    f = [v / 255 for v in c]
    f = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in f]
    return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2]


def ratio(a, b):
    x, y = sorted((luminance(a), luminance(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def contrast(args):
    if not args or len(args) % 2:
        sys.exit("Give colours in pairs: FG BG [FG BG ...]")
    for fg, bg in zip(args[::2], args[1::2]):
        r = ratio(rgb(fg), rgb(bg))
        use = "body text" if r >= 4.5 else "large text only" if r >= 3 else "decoration only"
        # Round down so a failing pair never prints as a pass.
        print(f"{fg} on {bg}: {int(r * 100) / 100:.2f}:1  {use}")


def extract(args):
    try:
        from PIL import Image, ImageOps
    except ImportError:
        sys.exit("Pillow is missing. Run this script with the skill's .venv (setup is in SKILL.md).")
    n = 8
    if "--n" in args:
        i = args.index("--n")
        n = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    if not args:
        sys.exit("Give at least one image.")
    tiles = []
    for path in args:
        im = ImageOps.exif_transpose(Image.open(path)).convert("RGBA")
        base = Image.new("RGBA", im.size, "white")
        tiles.append(Image.alpha_composite(base, im).convert("RGB").resize((160, 160)))
    # Every image gets equal weight, whatever its size.
    sheet = Image.new("RGB", (160 * len(tiles), 160))
    for i, t in enumerate(tiles):
        sheet.paste(t, (160 * i, 0))
    q = sheet.quantize(colors=n, method=Image.Quantize.MEDIANCUT, kmeans=3)
    pal, total = q.getpalette(), sheet.width * sheet.height
    for count, idx in sorted(q.getcolors(), reverse=True):
        r, g, b = pal[idx * 3:idx * 3 + 3]
        print(f"#{r:02X}{g:02X}{b:02X}  rgb({r}, {g}, {b})  {100 * count / total:.1f}%")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("extract", "contrast"):
        sys.exit(__doc__)
    {"extract": extract, "contrast": contrast}[sys.argv[1]](sys.argv[2:])
