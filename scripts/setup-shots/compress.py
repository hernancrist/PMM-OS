#!/usr/bin/env python3
"""Shrink the rendered setup illustrations in docs/images/setup/ (needs Pillow).

Only a PNG over LIMIT bytes is touched: it is reduced to a 256-colour palette with
dithering (no banding on shadows), which keeps flat UI crisp at a fraction of the size.
Run after render.js:

    python3 scripts/setup-shots/compress.py
"""
import glob, os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIMIT = 380 * 1024
for f in sorted(glob.glob(os.path.join(ROOT, "docs", "images", "setup", "*.png"))):
    before = os.path.getsize(f)
    if before <= LIMIT:
        print("%s %d KB (kept)" % (os.path.relpath(f, ROOT), before // 1024))
        continue
    img = Image.open(f).convert("RGB")
    palette = img.quantize(colors=256, method=Image.Quantize.FASTOCTREE)
    img.quantize(palette=palette, dither=Image.Dither.FLOYDSTEINBERG).save(f, optimize=True)
    print("%s %d KB -> %d KB" % (os.path.relpath(f, ROOT), before // 1024, os.path.getsize(f) // 1024))
