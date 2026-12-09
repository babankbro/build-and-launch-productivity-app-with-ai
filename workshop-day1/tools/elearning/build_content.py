"""Generate the e-learning content (modules, labs, quizzes, prompts page) and copy images and downloads.

usage: python -I build_content.py
Sources: ../../prompts (exact prompts that were run), ../../logs (real replies), ../../shots (real screenshots).
"""
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import part_a  # noqa: E402
import part_b  # noqa: E402
import part_c  # noqa: E402
from common import SITE, WS, prompt  # noqa: E402

TITLES = {
    "00": ("Overview & the Way We Build Sites", "ภาพรวมและรูปแบบการสร้างเว็บ"),
    "01": ("Tools Setup", "เตรียมเครื่องมือ"),
    "02": ("Prompting an AI Agent", "วิธีสั่งงาน AI ให้ได้ผล"),
    "03": ("Exercise 1 · Clone a Template and Continue", "โจทย์ 1 · clone template แล้วทำต่อ"),
    "04": ("Exercise 2A · Build from Scratch and Verify", "โจทย์ 2 · สร้างจากศูนย์และตรวจตัวเลข"),
    "05": ("Exercise 2B · Improve UX/UI Step by Step", "โจทย์ 2 · ปรับ UX/UI ทีละเรื่อง"),
    "06": ("Exercise 3 · Knowledge First with Obsidian", "โจทย์ 3 · เขียนความรู้ก่อน แล้วสร้างเว็บของตนเอง"),
    "07": ("Go Online & Check Your Work", "ส่งขึ้นออนไลน์และตรวจงาน"),
    "08": ("Supplement · GitHub, Vercel and Running Sites", "คู่มือเสริม · GitHub, Vercel และการรันเว็บ"),
}

M = {**part_a.M, **part_b.M, **part_c.M}
L = {**part_a.L, **part_b.L, **part_c.L}
X = {**part_a.X, **part_b.X, **part_c.X}

c = SITE / "content"
for sub in ("modules", "labs", "exams", "downloads"):
    (c / sub).mkdir(parents=True, exist_ok=True)

for mid in TITLES:
    (c / "modules" / f"module-{mid}.md").write_text(M[mid].strip() + "\n", encoding="utf-8", newline="\n")
    (c / "labs" / f"lab-{mid}.md").write_text(L[mid].strip() + "\n", encoding="utf-8", newline="\n")
    exam = {"moduleId": mid, "title": TITLES[mid][0], "titleTh": TITLES[mid][1], "timeMinutes": 10, "questions": X[mid]}
    (c / "exams" / f"exam-{mid}.json").write_text(json.dumps(exam, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

# ---------------- prompts page
P1 = ["clone ติดตั้ง และให้ AI อธิบายโครง", "เปลี่ยนเป็นหน่วยงานของตนเอง", "เพิ่มบริการใหม่จากข้อมูลดิบ", "เพิ่มคำถามพบบ่อย และตรวจการค้นหา", "ปรับหน้าตา 2 จุด", "commit และเตรียมส่งขึ้นออนไลน์"]
P2 = ["ให้ AI อ่านข้อมูลก่อน", "เขียนแผนลงไฟล์ และนิยามคำว่า ชนกัน", "สร้างรุ่นแรก: ตารางรายสัปดาห์", "เตือนรายการที่เวลาชนกัน", "ตรวจตัวเลขด้วยวิธีที่แยกจากโค้ดเดิม", "UX/UI 1 · การ์ดสรุปและสีประจำห้อง", "UX/UI 2 · ตัวกรอง", "UX/UI 3 · ใช้ได้บนมือถือ", "UX/UI 4 · รายละเอียด ความจุห้อง และการเข้าถึง", "เตรียมส่งงาน"]
P3 = ["เขียนโจทย์ลงโน้ต", "จัดข้อความดิบเป็นตาราง", "นิยาม กติกา และตัวเลขตรวจสอบ", "ออกแบบหน้าจอและเกณฑ์ตรวจรับ", "สร้างเว็บจากโน้ตทั้งหมด", "แก้สิ่งที่ตรวจด้วยตาแล้วพบ"]

out = ["คำสั่งทุกข้อในหน้านี้คือข้อความเดียวกับที่รันจริงใน Antigravity เมื่อ 8 ธ.ค. 2569 กดปุ่มคัดลอกที่มุมกล่อง แล้วแทนข้อมูลตัวอย่างด้วยข้อมูลของท่าน\n",
       "> [!TIP]\n> ใช้บทสนทนาเดียวกันตลอดหนึ่งโจทย์ และตรวจจุดตรวจในใบงานหลังทุกคำสั่ง\n",
       "## ทดสอบหลังติดตั้ง\n", "```prompt\nสร้างไฟล์ hello.txt มีข้อความ ok หนึ่งบรรทัด แล้วตอบสั้น ๆ ว่าทำอะไรไป\n```\n",
       "## โจทย์ 1 · เว็บคู่มือบริการของหน่วยงาน (6 คำสั่ง)\n", "โฟลเดอร์ทำงาน: `workshop` · บทเรียน: [บทที่ 03](/module/03) · ใบงาน: [Lab 03](/lab/03)\n"]
for i, t in enumerate(P1, 1):
    out += [f"### 1.{i} {t}\n", prompt(f"p1/{i:02d}")]
out += ["## โจทย์ 2 · ตารางการใช้ห้องประชุม (10 คำสั่ง)\n", "โฟลเดอร์ทำงาน: `room-schedule` · บทเรียน: [บทที่ 04](/module/04) และ [05](/module/05) · ใบงาน: [Lab 04](/lab/04) และ [Lab 05](/lab/05)\n"]
for i, t in enumerate(P2, 1):
    out += [f"### 2.{i} {t}\n", prompt(f"p2/{i:02d}")]
out += ["## โจทย์ 3 · เว็บของตนเองจากคลังความรู้ (6 คำสั่ง)\n", "โฟลเดอร์ทำงาน: `my-web-vault` · บทเรียน: [บทที่ 06](/module/06) · ใบงาน: [Lab 06](/lab/06)\n"]
for i, t in enumerate(P3, 1):
    out += [f"### 3.{i} {t}\n", prompt(f"p3/{i:02d}")]
P8 = [("สร้าง repo และ push ครั้งแรก", part_c.P_CREATE), ("clone repo ลงโฟลเดอร์ใหม่", part_c.P_CLONE),
      ("รันเว็บด้วย npx serve", part_c.P_RUN), ("หยุดเว็บเซิร์ฟเวอร์", part_c.P_STOP),
      ("แก้เว็บ ยังไม่ commit", part_c.P_EDIT), ("commit และ push", part_c.P_PUSH)]
out += ["## คู่มือเสริม · GitHub และ Vercel (6 คำสั่ง)\n",
        "รันจริงเมื่อ 9 ธ.ค. 2569 · โฟลเดอร์ทำงาน: `room-schedule-demo` และ `clone-test` · บทเรียน: [บทที่ 08](/module/08) · ใบงาน: [Lab 08](/lab/08)\n"]
for i, (t, text) in enumerate(P8, 1):
    out += [f"### 8.{i} {t}\n", f"```prompt\n{text}\n```\n"]
out += ["## คำสั่งสั้นที่ใช้ได้ทุกเมื่อ\n",
        "| สถานการณ์ | พิมพ์ว่า |\n|---|---|\n"
        "| ไม่แน่ใจว่า AI จะทำอะไร | ก่อนลงมือ บอกแผนเป็นข้อ ๆ ว่าจะแก้ไฟล์ใด แล้วรอฉันตอบ |\n"
        "| อ่านคำตอบไม่เข้าใจ | อธิบายใหม่เป็นภาษาที่คนไม่ได้เขียนโปรแกรมเข้าใจ ไม่เกิน 5 บรรทัด |\n"
        "| หน้าเว็บพังหลังแก้ | ย้อนการแก้ล่าสุดทั้งหมด แล้วบอกว่าย้อนไฟล์ใด |\n"
        "| ตัวเลขไม่ตรงกับ Excel | ตัวเลข (ชื่อ) ต้องได้ (ค่า) เพราะ (นิยาม) หาสาเหตุแล้วแก้ ห้ามแก้ไฟล์ข้อมูล |\n"
        "| อยากรู้ว่าแก้อะไรไปบ้าง | สรุปรายการไฟล์ที่สร้างและแก้ในบทสนทนานี้ พร้อมเหตุผลบรรทัดเดียวต่อไฟล์ |\n"
        "| จะพักแล้วกลับมาทำต่อ | บันทึกสถานะงานและสิ่งที่ยังไม่เสร็จลงไฟล์ NOTES.md |\n",
        "## คำสั่งสำหรับ Docker\n",
        "```prompt\nสร้าง Dockerfile สำหรับเว็บนี้ ใช้ nginx:alpine เสิร์ฟไฟล์ของเว็บ ถ้าเว็บต้อง build ให้ build ใน Dockerfile แล้วเสิร์ฟไฟล์ผลลัพธ์ และสร้าง .dockerignore บอกคำสั่ง build และ run ที่ใช้เปิดที่พอร์ต 8080\n```\n"]
(c / "prompts.md").write_text("\n".join(out), encoding="utf-8", newline="\n")

# ---------------- images and downloads
shots = WS / "shots"
img = SITE / "public" / "images"
plan = {
    "cover": ["p1-05-home.jpg"],
    "e1": ["p1-00-home.jpg", "p1-00-service.jpg", "p1-00-search.jpg", "p1-00-mobile.jpg", "p1-03-service.jpg", "p1-03-home.jpg", "p1-04-search.jpg", "p1-05-home.jpg", "p1-05-service.jpg"],
    "e2": ["p2-03.jpg", "p2-04.jpg", "p2-04b.jpg", "p2-06.jpg", "p2-07.jpg", "p2-07x.jpg", "p2-08.jpg", "p2-08b.jpg", "p2-09.jpg", "p2-final.jpg"],
    "e3": ["p3-web-before.jpg", "p3-web.jpg", "p3-web-mobile2.jpg"],
    "ref": ["ref-course-020.jpg"],
}
for sub, names in plan.items():
    (img / sub).mkdir(parents=True, exist_ok=True)
    for n in names:
        shutil.copy2(shots / n, img / sub / n)
# cropped screenshots of the Antigravity and Obsidian apps (run in the app on 8 Dec 2026, see logs/gui-run.md)
(img / "agy").mkdir(parents=True, exist_ok=True)
for p in sorted((shots / "agy" / "crop").glob("*.png")):
    shutil.copy2(p, img / "agy" / p.name)
(img / "setup").mkdir(parents=True, exist_ok=True)
for n in ("06-node-download.jpg", "07-git-download.jpg", "08-agy-download.jpg"):
    shutil.copy2(WS.parent / "Assets" / "setup-guide" / n, img / "setup" / n)

# supplementary guide (module 08): screenshots of the real run on 9 Dec 2026, see logs/gui-run.md
guide_imgs = sorted(set(re.findall(r"/images/guide/([\w.-]+)", part_c.M["08"])))
(img / "guide").mkdir(parents=True, exist_ok=True)
for n in guide_imgs:
    shutil.copy2(shots / "guide" / n, img / "guide" / n)

d = c / "downloads"
shutil.copy2(WS / "steps" / "p2-01" / "room-bookings.csv", d / "room-bookings.csv")
shutil.copy2(next((WS / "p3-my-web" / "raw").glob("*.txt")), d / "grants-raw.txt")
shutil.copy2(WS / "manual" / "manual.pdf", d / "manual-day1.pdf")
shutil.copy2(WS / "manual" / "guide.pdf", d / "guide-github-vercel.pdf")
print("modules", len(M), "labs", len(L), "exams", len(X), "images", sum(len(v) for v in plan.values()) + 3,
      "guide images", len(guide_imgs))
