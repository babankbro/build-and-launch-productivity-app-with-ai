"""Port MobileNav and Markdown from the original course site into the service-guide template."""
import pathlib
import re
import sys

SRC = pathlib.Path(r"D:\work\KSU\Problem\ps-web\src\components")
DST = pathlib.Path(sys.argv[1]) / "src" / "components"

nav = (SRC / "MobileNav.tsx").read_text(encoding="utf-8")
nav = nav.replace('import type { ModuleMeta } from "@/content/types";', 'import type { ServiceMeta } from "@/lib/content";')
nav = nav.replace("modules: ModuleMeta[]", "services: ServiceMeta[]").replace("{ modules }", "{ services }")
nav = nav.replace("modules={modules}", "services={services}")
assert "modules" not in nav
(DST / "MobileNav.tsx").write_text(nav, encoding="utf-8", newline="\n")

md = (SRC / "Markdown.tsx").read_text(encoding="utf-8")
for line in ('import remarkMath from "remark-math";\n', 'import rehypeKatex from "rehype-katex";\n', 'import CodeBlock from "./CodeBlock";\n'):
    md = md.replace(line, "")
md = re.sub(r"  pre\(\{ children \}\) \{\n    return <CodeBlock>\{children\}</CodeBlock>;\n  \},\n", "", md)
md = re.sub(r"/\*\* remark-math.*?\n}\n\n", "", md, flags=re.S)
md = md.replace("remarkPlugins={[remarkGfm, remarkMath]} rehypePlugins={[rehypeKatex, rehypeSlug]}",
                "remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSlug]}")
md = md.replace("{normalizeDisplayMath(children)}", "{children}")
md = md.replace('label: "ฝึกทำ"', 'label: "คำถาม"').replace('label: "เฉลย"', 'label: "คำตอบ"')
assert "Katex" not in md and "normalizeDisplayMath" not in md and "CodeBlock" not in md
(DST / "Markdown.tsx").write_text(md, encoding="utf-8", newline="\n")
print("ok")
