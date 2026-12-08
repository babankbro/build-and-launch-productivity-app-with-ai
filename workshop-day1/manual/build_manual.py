"""Build the 30-page learner manual (A4 HTML) for day 1: building websites with Antigravity.

Content lives in pages.py as PAGES. Real prompt texts are read from ../prompts, real replies from ../logs,
real screenshots from ../shots, so the manual always shows what was actually run.
Usage:  python -I build_manual.py     -> manual.html next to this file
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LOGOS = "logos"
SETUP = "../../Assets/setup-guide"


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def inline(s: str) -> str:
    """Inline markup: `code`, **bold**, [text](url) -> text."""
    s = re.sub(r"\[([^\]]+)\]\((?:file|https?)://[^)]*\)", r"`\1`", s)
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s


def md(text: str) -> str:
    """Small Markdown renderer for real AI replies and generated notes (headings, lists, tables, code, quotes)."""
    out, lines, i = [], text.replace("\r", "").split("\n"), 0
    in_list = None
    def close():
        nonlocal in_list
        if in_list:
            out.append(f"</{in_list}>")
            in_list = None
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            close()
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                buf.append(lines[j]); j += 1
            out.append(f"<pre>{esc(chr(10).join(buf))}</pre>")
            i = j + 1
            continue
        if ln.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            close()
            head = [c.strip() for c in ln.strip().strip("|").split("|")]
            j = i + 2
            rows = []
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")]); j += 1
            out.append("<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table>")
            i = j
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            close(); out.append(f"<h5>{inline(m.group(2))}</h5>"); i += 1; continue
        m = re.match(r"^\s*([-*]|\d+[.)])\s+(.*)$", ln)
        if m:
            kind = "ol" if m.group(1)[0].isdigit() else "ul"
            if in_list != kind:
                close(); out.append(f"<{kind}>"); in_list = kind
            out.append(f"<li>{inline(m.group(2))}</li>"); i += 1; continue
        if ln.strip() in ("---", "***"):
            close(); i += 1; continue
        if ln.startswith(">"):
            close(); out.append(f"<blockquote>{inline(ln.lstrip('> '))}</blockquote>"); i += 1; continue
        if not ln.strip():
            close(); i += 1; continue
        close(); out.append(f"<p>{inline(ln.strip())}</p>"); i += 1
    close()
    return "".join(out)


def prompt_text(ref: str) -> str:
    """ref like 'p2/03' -> the exact prompt text that was run."""
    return (ROOT / "prompts" / f"{ref}.txt").read_text(encoding="utf-8").strip()


def reply_text(ref: str, start: int = 0, end: int | None = None, after: str | None = None) -> str:
    """ref like 'p2-03' -> lines [start:end] of the real reply (or from the first line containing `after`)."""
    lines = (ROOT / "logs" / f"{ref}.reply.txt").read_text(encoding="utf-8").replace("\r", "").split("\n")
    if after:
        start = next(i for i, ln in enumerate(lines) if after in ln)
    return "\n".join(lines[start:end]).strip()


def meta_secs(ref: str) -> str:
    f = ROOT / "logs" / f"{ref}.meta.txt"
    m = re.search(r"secs=(\d+)", f.read_text()) if f.exists() else None
    return m.group(1) if m else "?"


CSS = r"""
:root {
  --ink: #152849; --muted: #4b5a73; --line: #dde3ec; --soft: #f4f6fa;
  --band: #14264a; --gold: #8e1518; --on-gold: #ffffff;
  --acc: #1a73c8; --acc-soft: #e6f1fc; --acc-deep: #155da3;
  --ok: #17844a; --ok-soft: #e2f4ea; --warn: #b4540a; --warn-soft: #fdf0e1; --bad: #b42318; --bad-soft: #fdecea;
  --pm: #1b2f5b; --pm-soft: #e9eef7;
  --e1: #1a73c8; --e2: #8e1518; --e3: #4369a5;
  --font: 'IBM Plex Sans Thai', 'Sarabun', 'Noto Sans Thai', system-ui, sans-serif;
  --num: 'IBM Plex Sans', 'IBM Plex Sans Thai', system-ui, sans-serif;
  --mono: 'IBM Plex Mono', Consolas, monospace;
}
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; background: #e9edf3; color: var(--ink); }
body { font: 400 13.3px/1.55 var(--font); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3, h4, h5, p, ul, ol, pre, blockquote { margin: 0; }
ul, ol { padding-left: 17px; }
code { font-family: var(--mono); font-size: .9em; background: #eef1f6; border-radius: 3px; padding: 0 3px; overflow-wrap: anywhere; }
.page { width: 210mm; height: 297mm; margin: 12px auto; background: #fff; overflow: hidden; position: relative;
        display: flex; flex-direction: column; box-shadow: 0 2px 14px rgba(15,27,46,.12); break-after: page; }
@media print { html, body { background: #fff; } .page { margin: 0; box-shadow: none; } }

.top { display: flex; align-items: center; gap: 9px; padding: 6px 10mm; border-bottom: 1px solid var(--line); }
.top img { height: 20px; }
.top .doc { font-size: 9.6px; color: var(--muted); line-height: 1.25; }
.top .doc b { color: var(--ink); display: block; font-size: 10px; }
.top .pg { margin-left: auto; font: 600 10px var(--num); color: var(--on-gold); background: var(--gold); border-radius: 4px; padding: 2px 8px; white-space: nowrap; }

.head { display: grid; grid-template-columns: 30mm minmax(0, 1fr); gap: 0 5mm; padding: 4mm 10mm 3.4mm; background: var(--band); color: #fff;
        border-bottom: 4px solid var(--kc, var(--acc)); }
.head .no { border-right: 1px solid rgba(255,255,255,.18); padding-right: 4mm; display: flex; flex-direction: column; justify-content: center; }
.head .no small { font-size: 9.6px; color: #b8c5da; font-weight: 600; letter-spacing: .03em; }
.head .no b { font: 700 24px/1.1 var(--num); margin-top: 2px; white-space: nowrap; }
.head .chips { display: flex; gap: 5px; flex-wrap: wrap; margin-bottom: 3px; }
.chip { font-size: 9.6px; font-weight: 600; border-radius: 4px; padding: 1px 7px; white-space: nowrap; background: rgba(255,255,255,.14); color: #dfe7f5; }
.chip.ex { background: var(--kc, var(--acc)); color: #fff; }
.chip.gold { background: var(--gold); color: var(--on-gold); }
.head h1 { font-size: 19px; line-height: 1.28; font-weight: 700; }
.head .lead { font-size: 10.8px; color: #c9d5e8; margin-top: 2px; }
.head code { background: rgba(255,255,255,.16); color: #fff; }
.page.e1 { --kc: var(--e1); } .page.e2 { --kc: var(--e2); } .page.e3 { --kc: var(--e3); } .page.e0 { --kc: var(--gold); }

.body { flex: 1; min-height: 0; padding: 4mm 10mm 2.5mm; display: flex; flex-direction: column; gap: 3.2mm; }
.body > *, .col > * { flex-shrink: 0; }
.sec > h2 { font-size: 12.2px; font-weight: 700; color: var(--acc-deep); margin-bottom: 3px; display: flex; align-items: center; gap: 6px; }
.sec > h2::before { content: ""; width: 4px; height: 12px; border-radius: 2px; background: var(--hc, var(--acc)); }
.sec > h2 small { font-weight: 500; color: var(--muted); font-size: 10px; }
.grid2 { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 3.2mm 5mm; }
.grid3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 3mm 4mm; }
.agystrip { display: grid; grid-template-columns: 29mm 34mm 36mm minmax(0, 1fr); gap: 3mm 4mm; align-items: start; }
.g64 { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: 3.2mm 5mm; }
.g46 { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.5fr); gap: 3.2mm 5mm; }
.g37 { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2.1fr); gap: 3.2mm 5mm; }
.nw td, .nw th { white-space: nowrap; }
.nw td:nth-child(2) { white-space: normal; }
.col { display: flex; flex-direction: column; gap: 3.2mm; min-width: 0; }

.goal { background: var(--acc-soft); border-radius: 6px; padding: 5px 10px; }
.goal b { color: var(--acc-deep); margin-right: 5px; }

.prm { border: 1.5px solid var(--kc, var(--acc)); border-radius: 7px; overflow: hidden; }
.prm .lb { font-size: 9.8px; font-weight: 700; color: #fff; background: var(--kc, var(--acc)); padding: 2px 9px; display: flex; justify-content: space-between; }
.prm .lb span { font-weight: 500; opacity: .9; }
.prm .tx { padding: 6px 10px; font-size: 12.6px; line-height: 1.55; background: #fbfcff; }
.cmd { border-radius: 6px; overflow: hidden; border: 1px solid #0f1b2e; }
.cmd .lb { font-size: 9.6px; font-weight: 600; color: #b8c5da; background: #16263f; padding: 2px 9px; }
.cmd .tx { font-family: var(--mono); font-size: 11.4px; background: #0f1b2e; color: #e6edf8; white-space: pre-wrap; padding: 6px 10px; line-height: 1.5; overflow-wrap: anywhere; }

.real { border: 1px solid var(--line); border-radius: 7px; overflow: hidden; display: flex; flex-direction: column; min-height: 0; }
.real .lb { font-size: 9.6px; font-weight: 700; color: var(--ok); background: var(--ok-soft); padding: 2px 9px; display: flex; justify-content: space-between; gap: 8px; }
.real .lb span { font-weight: 500; color: var(--muted); white-space: nowrap; }
.real .tx { padding: 5px 9px 6px; font-size: 10.9px; line-height: 1.5; background: #fcfdfc; overflow: hidden; position: relative; }
.real .tx > * + * { margin-top: 3px; }
.real .tx h5 { font-size: 11.4px; font-weight: 700; color: var(--ink); margin-top: 5px; }
.real .tx table { border-collapse: collapse; width: 100%; font-size: 10.1px; }
.real .tx th, .real .tx td { border: 1px solid var(--line); padding: 1px 5px; text-align: left; vertical-align: top; }
.real .tx th { background: var(--soft); font-weight: 600; }
.real .tx pre { font-family: var(--mono); font-size: 9.4px; background: var(--soft); border-radius: 4px; padding: 4px 6px; white-space: pre-wrap; overflow-wrap: anywhere; }
.real .tx blockquote { border-left: 3px solid var(--line); padding-left: 6px; color: var(--muted); }
.real .tx.clip::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 9mm; background: linear-gradient(rgba(252,253,252,0), #fcfdfc); }
.real .cut { font-size: 9.2px; color: var(--muted); padding: 1px 9px 3px; background: #fcfdfc; font-style: italic; }

figure { margin: 0; border: 1px solid var(--line); border-radius: 7px; overflow: hidden; background: var(--soft); display: flex; flex-direction: column; min-height: 0; }
figure .im { overflow: hidden; display: flex; justify-content: center; align-items: flex-start; background: #fff; }
figure img { display: block; width: 100%; height: auto; }
figure.phone .im { background: var(--soft); padding: 4px 0; }
figure.phone img { width: auto; max-width: 100%; border: 1px solid var(--line); border-radius: 8px; }
figcaption { font-size: 9.8px; color: var(--muted); padding: 3px 9px; border-top: 1px solid var(--line); background: var(--soft); }
figcaption b { color: var(--ok); }

.check h2 { --hc: var(--ok); color: var(--ok); }
.check ul { list-style: none; padding: 0; }
.check li { padding-left: 18px; position: relative; margin-bottom: 2px; }
.check li::before { content: "☐"; position: absolute; left: 0; color: var(--ok); font-weight: 700; }
.iss h2 { --hc: var(--bad); color: var(--bad); }
.iss table, table.t { width: 100%; border-collapse: collapse; font-size: 12.1px; }
.iss td, table.t td, table.t th { border-top: 1px solid var(--line); padding: 2.5px 6px; vertical-align: top; text-align: left; }
.iss tr:first-child td { border-top: 0; }
.iss td:first-child { width: 40%; color: var(--bad); font-weight: 600; padding-left: 0; }
table.t th { border-top: 0; font-size: 10px; color: var(--muted); font-weight: 600; border-bottom: 1px solid var(--line); }
table.t td:first-child, table.t th:first-child { padding-left: 0; }
table.t td b { color: var(--acc-deep); }
.why h2 { --hc: var(--pm); color: var(--pm); }
.why li::marker { color: var(--pm); }
.note { border-left: 4px solid var(--warn); background: var(--warn-soft); border-radius: 0 6px 6px 0; padding: 5px 10px; font-size: 12px; }
.note b { color: var(--warn); }
.tip { border-left: 4px solid var(--ok); background: var(--ok-soft); border-radius: 0 6px 6px 0; padding: 5px 10px; font-size: 12px; }
.tip b { color: var(--ok); }
.kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px; }
.kpis div { background: var(--acc-soft); border-radius: 6px; padding: 5px 9px; }
.kpis b { display: block; font: 700 17px var(--num); color: var(--acc-deep); }
.kpis span { font-size: 10px; color: var(--muted); }
.flowrow { display: flex; align-items: stretch; gap: 0; }
.flowrow div { flex: 1; background: var(--soft); border: 1px solid var(--line); border-radius: 6px; padding: 5px 7px; font-size: 10.6px; text-align: center; }
.flowrow div b { display: block; color: var(--acc-deep); font-size: 11.6px; }
.flowrow i { align-self: center; padding: 0 3px; color: var(--muted); font-style: normal; font-weight: 700; }
.steps { counter-reset: s; list-style: none; padding: 0; }
.steps li { counter-increment: s; padding-left: 24px; position: relative; margin-bottom: 3px; }
.steps li::before { content: counter(s); position: absolute; left: 0; top: 1px; width: 17px; height: 17px; border-radius: 50%; background: var(--kc, var(--acc)); color: #fff;
                    font: 700 10px/17px var(--num); text-align: center; }

.foot { display: flex; justify-content: space-between; gap: 10px; padding: 4px 10mm 5px; border-top: 1px solid var(--line); font-size: 9.6px; color: var(--muted); }
.foot b { color: var(--ink); }
.overflow { position: absolute; top: 2px; right: 2px; background: red; color: #fff; font-size: 11px; padding: 2px 6px; z-index: 9; }

.cover .hero { background: linear-gradient(120deg, #14264a 0%, #1b2f5b 55%, #155da3 100%); color: #fff; padding: 9mm 10mm 7mm; border-bottom: 5px solid; border-image: linear-gradient(90deg, #1a73c8 0%, #1a73c8 50%, #8e1518 100%) 1; }
.cover .eyebrow { font-size: 11px; font-weight: 600; color: #b8c5da; letter-spacing: .04em; }
.cover .eyebrow span { background: var(--gold); color: var(--on-gold); padding: 1px 8px; border-radius: 4px; margin-right: 8px; }
.cover .hero h1 { font: 700 29px/1.2 var(--font); margin-top: 6px; }
.cover .hero h2 { font-size: 15px; font-weight: 500; margin-top: 6px; color: #e6edf8; }
table.idx { width: 100%; border-collapse: collapse; font-size: 11.2px; }
.idx td { border-top: 1px solid var(--line); padding: 2px 6px; vertical-align: top; }
.idx td.p { text-align: right; font-family: var(--num); color: var(--muted); width: 46px; white-space: nowrap; }
.idx tr.grp td { background: var(--soft); font-weight: 700; color: var(--acc-deep); border-top: 0; }
"""

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700'
         '&family=IBM+Plex+Sans:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')

OVERFLOW_JS = """
<script>
document.fonts.ready.then(() => { window.addEventListener('load', check); if (document.readyState === 'complete') check(); });
function check() {
  document.querySelectorAll('.page').forEach((p, i) => {
    const b = p.querySelector('.body');
    if (b && b.lastElementChild) {
      const pad = parseFloat(getComputedStyle(b).paddingBottom);
      p.dataset.free = Math.round(b.getBoundingClientRect().bottom - pad - b.lastElementChild.getBoundingClientRect().bottom);
    }
    if (b && b.scrollHeight > b.clientHeight + 1 && !p.querySelector('.overflow')) {
      const d = document.createElement('div'); d.className = 'overflow';
      d.textContent = 'OVERFLOW p' + (i + 1) + ' +' + (b.scrollHeight - b.clientHeight) + 'px'; p.appendChild(d);
    }
  });
}
</script>"""


# ---------- block helpers used by pages.py ----------
def sec(title, inner, cls="", small=""):
    sm = f" <small>{esc(small)}</small>" if small else ""
    return f'<div class="sec {cls}"><h2>{inline(title)}{sm}</h2>{inner}</div>'


def goal(text):
    return f'<div class="goal"><b>เป้าหมาย</b>{inline(text)}</div>'


def prompt(ref, label=None, note=""):
    n = ref.split("/")[1]
    lb = label or f"พิมพ์คำสั่งนี้ใน Antigravity · คำสั่งที่ {int(n)}"
    return f'<div class="prm"><div class="lb">{esc(lb)}<span>{esc(note)}</span></div><div class="tx">{esc(prompt_text(ref))}</div></div>'


def prompt_raw(label, text, note=""):
    return f'<div class="prm"><div class="lb">{esc(label)}<span>{esc(note)}</span></div><div class="tx">{esc(text)}</div></div>'


def cmd(label, text):
    return f'<div class="cmd"><div class="lb">{esc(label)}</div><div class="tx">{esc(text)}</div></div>'


def real(ref, start=0, end=None, max_h=None, label="ผลจริงที่ Antigravity ตอบ", cut=True, after=None):
    style = f' style="max-height:{max_h}mm"' if max_h else ""
    note = '<div class="cut">… ตัดมาบางส่วน คำตอบเต็มอยู่ในโฟลเดอร์ logs</div>' if cut else ""
    return (f'<div class="real"><div class="lb">{esc(label)}<span>ใช้เวลา {meta_secs(ref)} วินาที</span></div>'
            f'<div class="tx{" clip" if max_h else ""}"{style}>{md(reply_text(ref, start, end, after))}</div>{note}</div>')


def real_file(path, label, start=0, end=None, max_h=None, cut=True, after=None):
    lines = (ROOT / path).read_text(encoding="utf-8-sig").replace("\r", "").split("\n")
    if after:  # begin at the first line that contains this text
        start = next(i for i, ln in enumerate(lines) if after in ln)
    body = "\n".join(lines[start:end]).strip()
    body = re.sub(r"^---\n.*?\n---\n", "", body, flags=re.S)
    style = f' style="max-height:{max_h}mm"' if max_h else ""
    note = '<div class="cut">… ตัดมาบางส่วน</div>' if cut else ""
    return (f'<div class="real"><div class="lb">{esc(label)}<span>ไฟล์ที่ AI สร้างจริง</span></div>'
            f'<div class="tx{" clip" if max_h else ""}"{style}>{md(body)}</div>{note}</div>')


def shot(name, caption, h=None, phone=False, src_dir="../shots"):
    style = f' style="max-height:{h}mm"' if h else ""
    istyle = f' style="max-height:{h}mm"' if (h and phone) else ""
    return (f'<figure class="{"phone" if phone else ""}"><div class="im"{style}><img src="{src_dir}/{name}"{istyle} alt=""></div>'
            f'<figcaption><b>ภาพหน้าจอจริง</b> · {inline(caption)}</figcaption></figure>')


def check(items, title="จุดตรวจ"):
    return sec(title, "<ul>" + "".join(f"<li>{inline(s)}</li>" for s in items) + "</ul>", "check")


def issues(rows, title="ถ้าไม่เป็นตามนี้"):
    return sec(title, "<table>" + "".join(f"<tr><td>{inline(a)}</td><td>{inline(b)}</td></tr>" for a, b in rows) + "</table>", "iss")


def why(items, title="ทำไมต้องสั่งแบบนี้"):
    return sec(title, "<ul>" + "".join(f"<li>{inline(s)}</li>" for s in items) + "</ul>", "why")


def table(head, rows):
    return ('<table class="t"><tr>' + "".join(f"<th>{inline(h)}</th>" for h in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table>")


def note(text, kind="note", label="ข้อควรระวัง"):
    return f'<div class="{kind}"><b>{esc(label)}</b> {inline(text)}</div>'


def steps(items):
    return '<ol class="steps">' + "".join(f"<li>{inline(s)}</li>" for s in items) + "</ol>"


def flowrow(items):
    parts = []
    for i, (a, b) in enumerate(items):
        if i:
            parts.append("<i>→</i>")
        parts.append(f"<div><b>{inline(a)}</b>{inline(b)}</div>")
    return f'<div class="flowrow">{"".join(parts)}</div>'


def top(n, total):
    return (f'<div class="top"><img src="{LOGOS}/ksu.png" alt=""><img src="{LOGOS}/eng.png" alt=""><img src="{LOGOS}/ceai.png" alt="">'
            f'<div class="doc"><b>คู่มืออบรม · สร้างเว็บด้วย Antigravity</b>'
            f'Build and Launch Productivity App with AI · วันที่ 1 · อังคาร 8 ธ.ค. 2569</div>'
            f'<div class="pg">หน้า {n}/{total}</div></div>')


def page(p, n, total):
    ex = p.get("ex", 0)
    chips = "".join(f'<span class="chip {c}">{esc(t)}</span>' for c, t in p.get("chips", []))
    head = ('<div class="head"><div class="no">'
            f'<small>{esc(p["no_label"])}</small><b>{esc(p["no"])}</b></div>'
            f'<div><div class="chips">{chips}</div><h1>{inline(p["title"])}</h1>'
            f'<div class="lead">{inline(p.get("lead", ""))}</div></div></div>')
    return (f'<section class="page e{ex}">{top(n, total)}{head}<div class="body">{p["body"]}</div>'
            f'<div class="foot"><span>{inline(p.get("foot", ""))}</span><span>{inline(p.get("src", ""))}</span></div></section>')


def build():
    sys.path.insert(0, str(HERE))
    import pages
    PAGES = pages.build_pages(sys.modules[__name__])
    total = len(PAGES)
    parts = []
    for i, p in enumerate(PAGES, start=1):
        parts.append(p["html"](i, total) if "html" in p else page(p, i, total))
    doc = (f'<!doctype html><html lang="th"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<title>คู่มืออบรม สร้างเว็บด้วย Antigravity</title>{FONTS}<style>{CSS}</style></head>'
           f'<body>{"".join(parts)}{OVERFLOW_JS}</body></html>')
    out = HERE / "manual.html"
    out.write_text(doc, encoding="utf-8")
    print(out, "pages", total)


if __name__ == "__main__":
    build()
