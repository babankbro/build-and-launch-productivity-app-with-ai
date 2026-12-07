"""Paste a real QR code for the participant-list link into an announcement image.

Usage:
  python add_qr.py "https://link"                       # landscape: people version -> final
  python add_qr.py "https://link" --src IN.png --out OUT.png --box L T R B
Defaults: --src announce-activity1-people.png  --out announce-activity1-final.png
          --box 2640 1593 3186 2139  (dashed placeholder in the 3508x2480 landscape image)
The input image is left unchanged.  Needs: pip install qrcode pillow
"""
import argparse
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PURPLE = (59, 26, 107)  # dark purple, close to the poster's headings


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--src", default="announce-activity1-people.png")
    ap.add_argument("--out", default="announce-activity1-final.png")
    ap.add_argument("--box", type=int, nargs=4, default=[2640, 1593, 3186, 2139],
                    metavar=("L", "T", "R", "B"), help="placeholder box (outer edge of the dashed square)")
    ap.add_argument("--pad", type=int, default=14, help="extra white-out around the box to hide the dashes")
    a = ap.parse_args()

    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, box_size=20)
    qr.add_data(a.url)
    qr.make(fit=True)
    code = qr.make_image(fill_color=PURPLE, back_color="white").convert("RGB")

    left, top, right, bottom = a.box
    side = min(right - left, bottom - top)
    code = code.resize((side, side), Image.NEAREST)

    im = Image.open(HERE / a.src).convert("RGB")
    # white out the dashed placeholder border, then paste the code (its 2-module white margin is the quiet zone)
    p = a.pad
    ImageDraw.Draw(im).rectangle((left - p, top - p, right + p, bottom + p), fill="white")
    im.paste(code, (left, top))
    im.save(HERE / a.out)
    print(f"saved {a.out} with QR for: {a.url}")


if __name__ == "__main__":
    main()
