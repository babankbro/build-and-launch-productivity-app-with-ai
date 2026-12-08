"""Save an app screenshot as raw + publishable PNG.

python -I redact.py SRC NAME [--blur x0,y0,x1,y1 ...] [--crop x0,y0,x1,y1]

- raw copy  -> workshop-day1/shots/agy/raw/NAME.png (untouched)
- published -> workshop-day1/shots/agy/NAME.png (blurred boxes, then cropped)
Blur/crop coordinates are pixels of SRC (same frame as the computer-use screenshot).
"""
import argparse
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[2] / "shots" / "agy"


def box(s):
    return tuple(int(v) for v in s.split(","))


ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("name")
ap.add_argument("--blur", type=box, action="append", default=[])
ap.add_argument("--crop", type=box)
a = ap.parse_args()

im = Image.open(a.src).convert("RGB")
(ROOT / "raw").mkdir(parents=True, exist_ok=True)
im.save(ROOT / "raw" / f"{a.name}.png")

for b in a.blur:
    region = im.crop(b).filter(ImageFilter.GaussianBlur(12))
    im.paste(region, b[:2])
if a.crop:
    im = im.crop(a.crop)
im.save(ROOT / f"{a.name}.png", optimize=True)
print(a.name, im.size)
