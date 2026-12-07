"""Helpers for generating the e-learning content from the real prompt runs (prompts/, logs/, shots/)."""
import re
from pathlib import Path

WS = Path(__file__).resolve().parents[2]          # workshop-day1
SITE = WS.parent / "elearning"
REPO = "https://github.com/babankbro/service-guide-template.git"


def prompt_text(ref: str) -> str:
    t = (WS / "prompts" / f"{ref}.txt").read_text(encoding="utf-8").strip()
    return re.sub(r"\S*remotes/service-guide-template\.git", REPO, t)


def prompt(ref: str) -> str:
    """Fenced prompt block with a copy button."""
    return f"```prompt\n{prompt_text(ref)}\n```\n"


def secs(ref: str) -> str:
    m = re.search(r"secs=(\d+)", (WS / "logs" / f"{ref}.meta.txt").read_text())
    return m.group(1) if m else "?"


def clean(md: str) -> str:
    md = re.sub(r"\[([^\]]+)\]\((?:file|https?)://[^)]*\)", r"`\1`", md)
    md = re.sub(r"^#{1,4}\s+(.*)$", r"**\1**", md, flags=re.M)
    md = md.replace("$", "\\$")           # keep remark-math from reading money or LaTeX
    return md.strip()


def reply(ref: str, after: str | None = None, until: str | None = None, max_lines: int = 40, title="คำตอบจริงของ Antigravity") -> str:
    """Excerpt of the real reply, rendered as Markdown inside a collapsible box."""
    lines = (WS / "logs" / f"{ref}.reply.txt").read_text(encoding="utf-8").replace("\r", "").split("\n")
    start = next(i for i, ln in enumerate(lines) if after in ln) if after else 0
    end = len(lines)
    if until:
        end = next((i for i in range(start + 1, len(lines)) if until in lines[i]), len(lines))
    part = lines[start:end][:max_lines]
    cut = (end - start) > max_lines
    body = clean("\n".join(part))
    note = "\n\n*… ตัดมาบางส่วน*" if cut else ""
    return (f"<details>\n<summary>{title} (ใช้เวลา {secs(ref)} วินาที)</summary>\n\n{body}{note}\n\n</details>\n")


def file_excerpt(rel: str, title: str, after: str | None = None, max_lines: int = 40, lang: str = "") -> str:
    lines = (WS / rel).read_text(encoding="utf-8-sig").replace("\r", "").split("\n")
    start = next(i for i, ln in enumerate(lines) if after in ln) if after else 0
    part = lines[start:start + max_lines]
    cut = len(lines) - start > max_lines
    if lang:
        body = f"```{lang}\n" + "\n".join(part).strip() + "\n```"
    else:
        txt = "\n".join(part)
        txt = re.sub(r"^---\n.*?\n---\n", "", txt, flags=re.S)
        body = clean(txt).replace("```mermaid", "```text")
    note = "\n\n*… ตัดมาบางส่วน*" if cut else ""
    return f"<details>\n<summary>{title}</summary>\n\n{body}{note}\n\n</details>\n"


def img(path: str, caption: str) -> str:
    return f"![{caption}](/images/{path})\n"


def logo(name: str, label: str = "") -> str:
    """Inline tool logo (rendered small, without a caption)."""
    return f"![{label or name}](/images/logos/{name}.svg)"


def logo_strip(items) -> str:
    """Row of logo cards: items = [(file name, label), ...]."""
    cells = "".join(f'<span><img src="/images/logos/{n}.svg" alt="{l}">{l}</span>' for n, l in items)
    return f'<div class="logo-strip">{cells}</div>\n'


def q(n, question, choices, answer, explanation):
    keys = ["ก", "ข", "ค", "ง"]
    return {"id": n, "question": question, "choices": [{"key": k, "text": c} for k, c in zip(keys, choices)],
            "answer": answer, "explanation": explanation}
