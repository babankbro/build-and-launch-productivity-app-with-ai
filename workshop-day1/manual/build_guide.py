"""Build the supplementary guide (A4 HTML): GitHub repo, clone, run with node, gh and token, Vercel, edit and push.

Reuses the CSS and block helpers of build_manual.py; content lives in pages_guide.py; screenshots in ../shots/guide.
Usage:  python -I build_guide.py     -> guide.html next to this file
        node ../tools/shot/pdf.mjs guide.html guide.pdf
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_manual as b  # noqa: E402
import pages_guide  # noqa: E402


def top(n, total):
    return (f'<div class="top"><img src="{b.LOGOS}/ksu.png" alt=""><img src="{b.LOGOS}/eng.png" alt=""><img src="{b.LOGOS}/ceai.png" alt="">'
            f'<div class="doc"><b>คู่มือเสริม · GitHub, Vercel และการรันเว็บด้วย Antigravity</b>'
            f'Build and Launch Productivity App with AI · ใช้คู่กับคู่มืออบรมวันที่ 1</div>'
            f'<div class="pg">หน้า {n}/{total}</div></div>')


CSS_EXTRA = """
.head .lead { font-size: 11.2px; line-height: 1.5; }
.body figure img { max-height: inherit; object-fit: contain; }
"""


def build():
    b.top = top
    pages = pages_guide.pages(b)
    total = len(pages)
    parts = [p["html"](i, total) if "html" in p else b.page(p, i, total) for i, p in enumerate(pages, start=1)]
    doc = (f'<!doctype html><html lang="th"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<title>คู่มือเสริม GitHub และ Vercel</title>{b.FONTS}<style>{b.CSS}{CSS_EXTRA}</style></head>'
           f'<body>{"".join(parts)}{b.OVERFLOW_JS}</body></html>')
    doc = doc.replace("&lt;br&gt;", "<br>")  # line break inside the 2-line lead
    out = HERE / "guide.html"
    out.write_text(doc, encoding="utf-8")
    print(out, "pages", total)


if __name__ == "__main__":
    build()
