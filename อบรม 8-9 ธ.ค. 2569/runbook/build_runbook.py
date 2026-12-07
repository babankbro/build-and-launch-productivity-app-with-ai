"""Build the facilitator run-of-show (คู่มือดำเนินการ) for activity 1 as one A4 HTML per day.

Content lives in day1.py / day2.py as a list PAGES (cover first). Each page is one agenda segment.
Inline markup in any text: `code` -> <code>, **bold** -> <b>.
Usage:  python -I build_runbook.py 1   (writes runbook-day1.html next to this file)
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOGOS = "../../../proposal/info/logos"

WHO = {  # role -> css class
    "วิทยากร": "w-spk", "ผู้เรียน": "w-lrn", "ผู้ช่วย": "w-ast", "ทีมงาน": "w-team",
    "ผู้รับผิดชอบโครงการ": "w-pm", "ผู้บริหาร": "w-exec", "ทุกคน": "w-team", "อ.ภูริ": "w-spk",
}
KIND_LABEL = {"main": "ปฏิบัติการ", "admin": "งานดำเนินการ", "break": "พัก", "open": "พิธีการ"}


def fmt(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s


def minutes(span: str) -> int:
    a, b = span.split("–")
    h1, m1 = map(int, a.split("."))
    h2, m2 = map(int, b.split("."))
    return (h2 * 60 + m2) - (h1 * 60 + m1)


CSS = r"""
:root {
  --ink: #0f1b2e; --muted: #4b5a73; --line: #dde3ec; --soft: #f4f6fa;
  --band: #0b1b33; --gold: #f2a20c; --on-gold: #0b1b33;
  --acc: #2b63d6; --acc-soft: #e8efff; --acc-deep: #1c45a0;
  --ok: #17844a; --ok-soft: #e2f4ea; --warn: #b4540a; --warn-soft: #fdf0e1; --bad: #b42318; --bad-soft: #fdecea;
  --pm: #6b3fb5; --pm-soft: #f0e9fb;
  --font: 'IBM Plex Sans Thai', 'Sarabun', 'Noto Sans Thai', system-ui, sans-serif;
  --num: 'IBM Plex Sans', 'IBM Plex Sans Thai', system-ui, sans-serif;
  --mono: 'IBM Plex Mono', Consolas, monospace;
}
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; background: #e9edf3; color: var(--ink); }
body { font: 400 13.4px/1.55 var(--font); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3, p, ul, ol { margin: 0; }
ul { padding-left: 16px; }
code { font-family: var(--mono); font-size: .92em; background: #eef1f6; border-radius: 3px; padding: 0 3px; }
.page { width: 210mm; height: 297mm; margin: 12px auto; background: #fff; overflow: hidden; position: relative;
        display: flex; flex-direction: column; box-shadow: 0 2px 14px rgba(15,27,46,.12); break-after: page; }
@media print { html, body { background: #fff; } .page { margin: 0; box-shadow: none; } }

/* top strip */
.top { display: flex; align-items: center; gap: 9px; padding: 6px 10mm; border-bottom: 1px solid var(--line); }
.top img { height: 20px; }
.top .doc { font-size: 9.6px; color: var(--muted); line-height: 1.25; }
.top .doc b { color: var(--ink); display: block; font-size: 10px; }
.top .pg { margin-left: auto; font: 600 10px var(--num); color: var(--on-gold); background: var(--gold); border-radius: 4px; padding: 2px 8px; white-space: nowrap; }

/* segment head */
.head { display: grid; grid-template-columns: 46mm minmax(0, 1fr); gap: 0 6mm; padding: 5mm 10mm 4mm; background: var(--band); color: #fff;
        border-bottom: 4px solid var(--kc, var(--acc)); }
.head .when { border-right: 1px solid rgba(255,255,255,.18); padding-right: 4mm; display: flex; flex-direction: column; justify-content: center; }
.head .day { font-size: 10px; color: #b8c5da; font-weight: 600; letter-spacing: .03em; }
.head .time { font: 700 25px/1.1 var(--num); letter-spacing: -.01em; margin-top: 2px; white-space: nowrap; }
.head .dur { font-size: 10.5px; color: #b8c5da; margin-top: 3px; }
.head .chips { display: flex; gap: 5px; flex-wrap: wrap; margin-bottom: 4px; }
.chip { font-size: 9.8px; font-weight: 600; border-radius: 4px; padding: 1px 7px; white-space: nowrap; }
.chip.mod { background: var(--acc); color: #fff; font-family: var(--num); }
.chip.kind { background: rgba(255,255,255,.14); color: #dfe7f5; }
.chip.ref { background: var(--gold); color: var(--on-gold); }
.head h1 { font-size: 21px; line-height: 1.28; font-weight: 700; }
.head .lead { font-size: 10.8px; color: #c9d5e8; margin-top: 3px; }
.page.k-break .head { --kc: #8a97ad; } .page.k-admin .head { --kc: var(--gold); } .page.k-open .head { --kc: var(--pm); }

.body { flex: 1; min-height: 0; padding: 5mm 10mm 3mm; display: flex; flex-direction: column; gap: 4.6mm; }
.sec h2 { font-size: 12.8px; font-weight: 700; color: var(--acc-deep); margin-bottom: 4px; display: flex; align-items: center; gap: 6px; }
.sec h2::before { content: ""; width: 4px; height: 13px; border-radius: 2px; background: var(--hc, var(--acc)); }

.goal { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 8px; align-items: stretch; }
.goal .g { background: var(--acc-soft); border-radius: 6px; padding: 6px 10px; }
.goal .g b { color: var(--acc-deep); margin-right: 5px; }
.goal .o { background: var(--ok-soft); border-radius: 6px; padding: 7px 10px; max-width: 64mm; font-size: 12px; }
.goal .o b { display: block; color: var(--ok); font-size: 10px; }

table.flow { width: 100%; border-collapse: collapse; }
.flow td { border-top: 1px solid var(--line); padding: 6px 6px; vertical-align: top; }
.flow tr:first-child td { border-top: 0; }
.flow td.t { width: 50px; font: 700 12px var(--num); color: var(--acc-deep); white-space: nowrap; padding-left: 0; }
.flow td.w { width: 108px; }
.who { display: inline-block; font-size: 10.6px; font-weight: 600; border-radius: 999px; padding: 1px 8px; white-space: nowrap; }
.w-spk { background: var(--acc-soft); color: var(--acc-deep); }
.w-lrn { background: var(--ok-soft); color: var(--ok); }
.w-ast { background: var(--warn-soft); color: var(--warn); }
.w-team { background: #eceff4; color: var(--muted); }
.w-pm { background: var(--pm-soft); color: var(--pm); }
.w-exec { background: #fff4d6; color: #7a5200; }

.prm { border: 1px solid var(--line); border-radius: 6px; overflow: hidden; }
.prm + .prm { margin-top: 5px; }
.prm .lb { font-size: 9.8px; font-weight: 600; color: var(--muted); background: var(--soft); padding: 2px 9px; border-bottom: 1px solid var(--line); }
.prm .tx { padding: 6px 10px; font-size: 12.2px; line-height: 1.55; }
.prm.cmd .tx { font-family: var(--mono); font-size: 12px; background: #0f1b2e; color: #e6edf8; white-space: pre-wrap; }

.grid2 { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 4.6mm 6mm; }
.say li { margin-bottom: 3px; color: #22324d; }
.say li::marker { color: var(--pm); }
.say .sec h2, .sec.say h2 { --hc: var(--pm); color: var(--pm); }
.sec.check h2 { --hc: var(--ok); color: var(--ok); }
.sec.check ul { list-style: none; padding: 0; }
.sec.check li { padding-left: 18px; position: relative; margin-bottom: 3px; }
.sec.check li::before { content: "☐"; position: absolute; left: 0; color: var(--ok); font-weight: 700; }
.sec.iss h2 { --hc: var(--bad); color: var(--bad); }
.iss table { width: 100%; border-collapse: collapse; font-size: 12px; }
.iss td { border-top: 1px solid var(--line); padding: 3px 5px; vertical-align: top; }
.iss tr:first-child td { border-top: 0; }
.iss td:first-child { width: 42%; color: var(--bad); font-weight: 600; padding-left: 0; }
.sec.mats h2 { --hc: var(--muted); color: var(--muted); }
.mats ul { padding-left: 14px; color: var(--muted); font-size: 12px; }
.note { border-left: 4px solid var(--warn); background: var(--warn-soft); border-radius: 0 6px 6px 0; padding: 6px 10px; font-size: 12px; }
.note b { color: var(--warn); }

.foot { display: flex; justify-content: space-between; gap: 10px; padding: 5px 10mm 6px; border-top: 1px solid var(--line); font-size: 9.8px; color: var(--muted); }
.foot b { color: var(--ink); }
.overflow { position: absolute; top: 2px; right: 2px; background: red; color: #fff; font-size: 11px; padding: 2px 6px; z-index: 9; }

/* cover */
.cover { font-size: 11.2px; }
.cover .hero { background: var(--band); color: #fff; padding: 8mm 10mm 6mm; border-bottom: 5px solid var(--gold); }
.cover .eyebrow { font-size: 11px; font-weight: 600; color: #b8c5da; letter-spacing: .04em; }
.cover .eyebrow span { background: var(--gold); color: var(--on-gold); padding: 1px 8px; border-radius: 4px; margin-right: 8px; }
.cover .hero h1 { font: 700 27px/1.15 var(--num); margin-top: 5px; }
.cover .hero h2 { font-size: 17px; font-weight: 600; margin-top: 6px; color: #e6edf8; }
.cover .hero p { font-size: 11.5px; color: #c9d5e8; margin-top: 6px; }
.cover .body { gap: 3.6mm; padding-top: 3.5mm; }
.kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px; }
.kpis div { background: var(--acc-soft); border-radius: 6px; padding: 5px 9px; }
.kpis b { display: block; font: 700 16px var(--num); color: var(--acc-deep); }
.kpis span { font-size: 10px; color: var(--muted); }
table.idx { width: 100%; border-collapse: collapse; font-size: 10.8px; }
.idx th { text-align: left; font-size: 10px; color: var(--muted); font-weight: 600; border-bottom: 1px solid var(--line); padding: 2px 6px; }
.idx td { border-top: 1px solid var(--line); padding: 0.8px 6px; }
.idx td.t { font: 700 10.6px var(--num); color: var(--acc-deep); white-space: nowrap; width: 84px; }
.idx td.p { text-align: right; font-family: var(--num); color: var(--muted); width: 40px; }
.idx tr.brk td { background: var(--soft); color: var(--muted); }
.idx td .chip.mod { font-size: 9px; padding: 0 4px; margin-right: 4px; }
.outc table { width: 100%; border-collapse: collapse; font-size: 10.8px; }
.outc td { border-top: 1px solid var(--line); padding: 3px 6px; vertical-align: top; }
.outc tr:first-child td { border-top: 0; }
.outc td:last-child { color: var(--ok); font-weight: 600; width: 38%; }
"""

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700'
         '&family=IBM+Plex+Sans:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')

OVERFLOW_JS = """
<script>
document.fonts.ready.then(() => {
  document.querySelectorAll('.page').forEach((p, i) => {
    const b = p.querySelector('.body');
    if (b && b.lastElementChild) {  // free space under the last block, read back with --dump-dom
      const pad = parseFloat(getComputedStyle(b).paddingBottom);
      p.dataset.free = Math.round(b.getBoundingClientRect().bottom - pad - b.lastElementChild.getBoundingClientRect().bottom);
    }
    if (b && b.scrollHeight > b.clientHeight + 1) {
      const d = document.createElement('div'); d.className = 'overflow';
      d.textContent = 'OVERFLOW p' + (i + 1) + ' +' + (b.scrollHeight - b.clientHeight) + 'px'; p.appendChild(d);
    }
  });
});
</script>"""


def top(meta, n, total):
    return (f'<div class="top"><img src="{LOGOS}/ksu.png" alt=""><img src="{LOGOS}/eng.png" alt="">'
            f'<img src="{LOGOS}/ceai.png" alt="">'
            f'<div class="doc"><b>คู่มือดำเนินการอบรม · Build and Launch Productivity App with AI</b>'
            f'สำหรับวิทยากร ผู้ช่วย และทีมงาน · กิจกรรมที่ 1 โครงการบริการวิชาการ AI 2570</div>'
            f'<div class="pg">{fmt(meta["day_label"])} · หน้า {n}/{total}</div></div>')


def flow_html(rows):
    out = ['<table class="flow">']
    for t, who, what in rows:
        chips = " ".join(f'<span class="who {WHO.get(w.strip(), "w-team")}">{fmt(w.strip())}</span>'
                         for w in who.split("+"))
        out.append(f'<tr><td class="t">{fmt(t)}</td><td class="w">{chips}</td><td>{fmt(what)}</td></tr>')
    out.append("</table>")
    return "".join(out)


def prompts_html(prompts):
    out = []
    for item in prompts:
        label, text = item[0], item[1]
        kind = item[2] if len(item) > 2 else "prompt"
        out.append(f'<div class="prm {"cmd" if kind == "cmd" else ""}"><div class="lb">{fmt(label)}</div>'
                   f'<div class="tx">{fmt(text)}</div></div>')
    return "".join(out)


def segment(meta, p, n, total, nxt):
    kind = p.get("kind", "main")
    dur = minutes(p["time"])
    chips = []
    if p.get("mod"):
        chips.append(f'<span class="chip mod">{fmt(p["mod"])}</span>')
    chips.append(f'<span class="chip kind">{KIND_LABEL.get(kind, "")}</span>')
    if p.get("ref"):
        chips.append(f'<span class="chip ref">{fmt(p["ref"])}</span>')
    h = [f'<section class="page k-{kind}">', top(meta, n, total),
         '<div class="head"><div class="when">'
         f'<div class="day">{fmt(meta["day_label"])} · {fmt(meta["date_short"])}</div>'
         f'<div class="time">{fmt(p["time"])}</div><div class="dur">{dur} นาที</div></div>'
         f'<div><div class="chips">{"".join(chips)}</div><h1>{fmt(p["title"])}</h1>'
         f'<div class="lead">ผู้นำ: {fmt(p["lead"])}</div></div></div>',
         '<div class="body">']
    out_box = f'<div class="o"><b>ผลงาน / หลักฐาน</b>{fmt(p["out"])}</div>' if p.get("out") else ""
    h.append(f'<div class="goal"><div class="g"><b>เป้าหมาย</b>{fmt(p["goal"])}</div>{out_box}</div>')
    h.append(f'<div class="sec"><h2>ลำดับการดำเนินการ</h2>{flow_html(p["flow"])}</div>')
    if p.get("prompts"):
        h.append(f'<div class="sec"><h2>คำสั่งที่ใช้ในช่วงนี้</h2>{prompts_html(p["prompts"])}</div>')
    if p.get("note"):
        h.append(f'<div class="note"><b>ข้อควรระวัง</b> {fmt(p["note"])}</div>')
    left, right = [], []
    if p.get("say"):
        left.append('<div class="sec say"><h2>ประเด็นที่วิทยากรควรพูด</h2><ul>'
                    + "".join(f"<li>{fmt(s)}</li>" for s in p["say"]) + "</ul></div>")
    if p.get("mats"):
        left.append('<div class="sec mats"><h2>สื่อและไฟล์ที่ต้องเปิด</h2><ul>'
                    + "".join(f"<li>{fmt(s)}</li>" for s in p["mats"]) + "</ul></div>")
    if p.get("check"):
        right.append('<div class="sec check"><h2>จุดตรวจ</h2><ul>'
                     + "".join(f"<li>{fmt(s)}</li>" for s in p["check"]) + "</ul></div>")
    if p.get("issues"):
        right.append('<div class="sec iss"><h2>ปัญหาที่พบบ่อย → วิธีแก้</h2><table>'
                     + "".join(f"<tr><td>{fmt(a)}</td><td>{fmt(b)}</td></tr>" for a, b in p["issues"])
                     + "</table></div>")
    if left or right:
        h.append(f'<div class="grid2"><div style="display:flex;flex-direction:column;gap:3.4mm">{"".join(left)}</div>'
                 f'<div style="display:flex;flex-direction:column;gap:3.4mm">{"".join(right)}</div></div>')
    h.append("</div>")
    nxt_txt = f'ช่วงถัดไป → <b>{fmt(nxt["time"])}</b> {fmt(nxt["title"])} · หน้า {n + 1}' if nxt else "จบวัน"
    h.append(f'<div class="foot"><span>{nxt_txt}</span><span>{fmt(p.get("src", meta["src"]))}</span></div>')
    h.append("</section>")
    return "".join(h)


def cover(meta, c, pages, total):
    idx = ['<table class="idx"><tr><th>เวลา</th><th>ช่วง</th><th style="text-align:right">หน้า</th></tr>']
    for i, p in enumerate(pages, start=2):
        mod = f'<span class="chip mod">{fmt(p["mod"])}</span>' if p.get("mod") else ""
        cls = ' class="brk"' if p.get("kind") in ("break", "admin") else ""
        idx.append(f'<tr{cls}><td class="t">{fmt(p["time"])}</td><td>{mod}{fmt(p["title"])}</td><td class="p">{i}</td></tr>')
    idx.append("</table>")
    kp = "".join(f"<div><b>{fmt(a)}</b><span>{fmt(b)}</span></div>" for a, b in c["kpis"])
    outc = "".join(f"<tr><td>{fmt(a)}</td><td>{fmt(b)}</td></tr>" for a, b in c["outcomes"])
    roles = "".join(f"<li>{fmt(r)}</li>" for r in c["roles"])
    rules = "".join(f"<li>{fmt(r)}</li>" for r in c["rules"])
    return (f'<section class="page cover">{top(meta, 1, total)}'
            f'<div class="hero"><p class="eyebrow"><span>คู่มือดำเนินการ</span>{fmt(c["eyebrow"])}</p>'
            f'<h1>{fmt(c["title"])}</h1><h2>{fmt(c["subtitle"])}</h2><p>{fmt(c["meta"])}</p></div>'
            f'<div class="body">'
            f'<div class="sec outc"><h2>ผลลัพธ์ที่ผู้เรียนต้องได้เมื่อจบวัน</h2><table>{outc}</table></div>'
            f'<div class="sec"><h2>ตัวเลขอ้างอิงสำหรับตรวจงาน (ไฟล์ตัวอย่าง ไม่กรอง)</h2><div class="kpis">{kp}</div></div>'
            f'<div class="sec"><h2>ลำดับทั้งวัน</h2>{"".join(idx)}</div>'
            f'<div class="grid2"><div class="sec"><h2>บทบาทในห้อง</h2><ul>{roles}</ul></div>'
            f'<div class="sec iss"><h2>กติกาที่ใช้ตลอดวัน</h2><ul>{rules}</ul></div></div>'
            f'</div><div class="foot"><span>{fmt(c["foot"])}</span><span>{fmt(meta["src"])}</span></div></section>')


def build(day: int):
    sys.path.insert(0, str(HERE))
    mod = __import__(f"day{day}")
    meta, pages = mod.META, mod.PAGES
    c, segs = pages[0], pages[1:]
    total = len(pages)
    parts = [cover(meta, c, segs, total)]
    for i, p in enumerate(segs):
        nxt = segs[i + 1] if i + 1 < len(segs) else None
        parts.append(segment(meta, p, i + 2, total, nxt))
    doc = (f'<!doctype html><html lang="th"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<title>คู่มือดำเนินการ {meta["day_label"]}</title>{FONTS}<style>{CSS}</style></head>'
           f'<body>{"".join(parts)}{OVERFLOW_JS}</body></html>')
    out = HERE / f"runbook-day{day}.html"
    out.write_text(doc, encoding="utf-8")
    print(out, "pages", total)


if __name__ == "__main__":
    for d in sys.argv[1:] or ["1", "2"]:
        build(int(d))
