"""Render PDF pages to PNG for checking. usage: python -I pdf2png.py in.pdf outdir [dpi] [pages e.g. 1,2,5]"""
import sys, pathlib, fitz
src, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 70
doc = fitz.open(src)
want = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else range(1, len(doc) + 1)
for n in want:
    doc[n - 1].get_pixmap(dpi=dpi).save(out / f"p{n:02d}.png")
print(len(doc), "pages")
