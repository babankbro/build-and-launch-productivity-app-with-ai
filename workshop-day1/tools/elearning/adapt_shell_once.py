"""One-off: adapt Sidebar, Header, layout, MarkdownContent, ExamClient and package.json copied from the reference site."""
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
bad = 0


def patch(rel, pairs, regex=False):
    global bad
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for a, b in pairs:
        if regex:
            t2, n = re.subn(a, lambda m: b, t, count=1, flags=re.S)
            if n != 1:
                print("MISSING", rel, a[:60]); bad += 1
            t = t2
        else:
            if a not in t:
                print("MISSING", rel, a[:60]); bad += 1
            t = t.replace(a, b)
    f.write_text(t, encoding="utf-8", newline="\n")


# ---------------- Sidebar
patch("components/Sidebar.tsx", [
    ('<SidebarLink href="/" label="ภาพรวมรายวิชา" isActive={pathname === "/"} onClick={onClose} />',
     '<SidebarLink href="/" label="ภาพรวมหลักสูตร" isActive={pathname === "/"} onClick={onClose} />'),
    ('<SidebarLink href="/exam-prep" label="🎯 แนวทางเตรียมสอบ" isActive={pathname === "/exam-prep"} onClick={onClose} />',
     '<SidebarLink href="/prompts" label="รวมคำสั่งทั้งหมด" isActive={pathname === "/prompts"} onClick={onClose} />'),
    ('          <SidebarLink href="/calc-examples" label="🧮 ตัวอย่างโจทย์คำนวณ" isActive={pathname === "/calc-examples"} onClick={onClose} />\n', ''),
    ('label={`Exam ${mod.id}: ${mod.titleTh}`}', 'label={`Quiz ${mod.id}: ${mod.titleTh}`}'),
    ('title="แบบทดสอบ (Exams)"', 'title="แบบทดสอบ (Quizzes)"'),
    ("  ClipboardCheck,\n", ""),
])
patch("components/Sidebar.tsx", [
    (r'          <SidebarSection title="แบบทบทวน \(Review Sheets\)".*?</SidebarSection>\n\n', ''),
    (r'          <SidebarSection title="แหล่งข้อมูล".*?</SidebarSection>',
     '''          <SidebarSection title="ไฟล์และแหล่งข้อมูล" icon={<FileText className="w-4 h-4" />} defaultOpen>
            <SidebarLink href="/api/content/downloads/manual-day1.pdf" label="คู่มืออบรม PDF 30 หน้า" external onClick={onClose} />
            <SidebarLink href="/api/content/downloads/room-bookings.csv" label="ข้อมูลโจทย์ 2: room-bookings.csv" external onClick={onClose} />
            <SidebarLink href="/api/content/downloads/grants-raw.txt" label="ข้อความดิบโจทย์ 3" external onClick={onClose} />
            <SidebarLink href="https://github.com/babankbro/service-guide-template" label="Template โจทย์ 1 (GitHub)" external onClick={onClose} />
            <SidebarLink href="https://antigravity.google/download" label="Antigravity" external onClick={onClose} />
            <SidebarLink href="https://nodejs.org/en/download" label="Node.js (LTS)" external onClick={onClose} />
            <SidebarLink href="https://git-scm.com/" label="Git" external onClick={onClose} />
            <SidebarLink href="https://obsidian.md/" label="Obsidian" external onClick={onClose} />
            <SidebarLink href="https://vercel.com/" label="Vercel" external onClick={onClose} />
          </SidebarSection>'''),
], regex=True)

# ---------------- Header
patch("components/Header.tsx", [
    ('import { Menu, Moon, Sun, Brain, Search, X, ExternalLink } from "lucide-react";',
     'import { Menu, Moon, Sun, Rocket, Search, X, TerminalSquare } from "lucide-react";'),
    ('<Brain className="w-4 h-4 text-white" />', '<Rocket className="w-4 h-4 text-white" />'),
    ('{course.code} · {course.part}', '{course.part}'),
    ('''          <a
            href="https://colab.research.google.com/"
            target="_blank"
            rel="noopener noreferrer"
            className="hidden sm:flex''', '''          <Link
            href="/prompts"
            className="hidden sm:flex'''),
    ('''            <ExternalLink className="w-4 h-4" />
            <span>Google Colab</span>
          </a>''', '''            <TerminalSquare className="w-4 h-4" />
            <span>รวมคำสั่ง</span>
          </Link>'''),
])

# ---------------- layout
patch("app/layout.tsx", [
    ('title: `${course.titleTh} — ${course.part} | ${course.code}`,', 'title: `${course.titleEn} — ${course.part}`,'),
    ('"สื่อการสอนออนไลน์รายวิชาปัญญาประดิษฐ์ 11 บทเรียน (AI Hierarchy, Machine Learning และ AI Agent) พร้อมใบงาน แบบทบทวน และแบบทดสอบ"',
     '"สื่อการเรียนรู้ออนไลน์ สร้างเว็บด้วยผู้ช่วย AI (Antigravity) 8 บทเรียน 3 โจทย์ พร้อมใบงาน คำสั่งที่รันจริง และแบบทดสอบ"'),
])

# ---------------- MarkdownContent: add a "prompt" block and friendlier labels
patch("components/MarkdownContent.tsx", [
    ('  bash: "Terminal",\n  sh: "Terminal",', '  bash: "Terminal",\n  sh: "Terminal",\n  powershell: "PowerShell",\n  prompt: "Prompt · คัดลอกไปวางใน Antigravity",\n  markdown: "Markdown",\n  md: "Markdown",'),
    ('<span className="output-label">Output</span>', '<span className="output-label">ผลลัพธ์จริง</span>'),
    ('    <div className="code-block-wrapper">', '    <div className={`code-block-wrapper${lang === "prompt" ? " prompt-block" : ""}`}>'),
])

css = root / "app" / "globals.css"
t = css.read_text(encoding="utf-8")
if "prompt-block" not in t:
    t += '''
/* กล่องคำสั่ง (```prompt) — ตัวอักษรอ่านง่าย ตัดบรรทัดอัตโนมัติ */
.prompt-block .code-block-header {
  background: #b45309;
  color: #fff;
}
.prompt-block .code-block-header .code-lang,
.prompt-block .code-block-header .code-copy {
  color: #fff;
}
.prompt-block pre.code-block {
  background: #fffbeb;
  color: #1f2937;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  font-family: var(--font-prompt), sans-serif;
  font-size: 0.95rem;
  line-height: 1.75;
}
.dark .prompt-block pre.code-block {
  background: #1c1917;
  color: #f5f5f4;
}
.prompt-block pre.code-block code {
  font-family: inherit;
  color: inherit;
  white-space: pre-wrap;
}
'''
    css.write_text(t, encoding="utf-8", newline="\n")

# ---------------- package.json
patch("package.json", [
    ('"name": "en-012-314-ai-elearning"', '"name": "build-app-with-ai-elearning"'),
    ('    "notebooks": "node scripts/build-notebooks.mjs",\n', ''),
    ('    "prebuild": "node scripts/build-notebooks.mjs",\n', '    "prebuild": "node scripts/check-content.mjs",\n'),
])
print("done, missing:", bad)
