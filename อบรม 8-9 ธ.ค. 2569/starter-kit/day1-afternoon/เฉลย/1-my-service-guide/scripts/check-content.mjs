// ตรวจเนื้อหาก่อน build: ทุกไฟล์ใน content/services ต้องมีส่วนหัวครบ และมีหัวข้อบังคับ 3 หัวข้อ
// ใช้:  npm run check
import fs from "node:fs";
import path from "node:path";

const dir = path.join(process.cwd(), "content", "services");
const REQUIRED_KEYS = ["title", "category", "summary", "time", "contact", "order", "keywords"];
const REQUIRED_HEADINGS = ["## ขั้นตอน", "## เอกสารที่ใช้", "## คำถามพบบ่อย"];

let errors = 0;
const files = fs.readdirSync(dir).filter((f) => f.endsWith(".md"));
for (const f of files) {
  const raw = fs.readFileSync(path.join(dir, f), "utf8").replace(/^﻿/, "");
  const m = /^---\r?\n([\s\S]*?)\r?\n---/.exec(raw);
  const problems = [];
  if (!/^[a-z0-9-]+\.md$/.test(f)) problems.push("ชื่อไฟล์ต้องเป็นอังกฤษตัวเล็ก ตัวเลข และขีดกลาง เช่น room-booking.md");
  if (!m) problems.push("ไม่มีส่วนหัวระหว่าง --- สองบรรทัด");
  else for (const k of REQUIRED_KEYS) if (!new RegExp(`^${k}:\\s*\\S`, "m").test(m[1])) problems.push(`ส่วนหัวขาด ${k}`);
  for (const h of REQUIRED_HEADINGS) if (!raw.includes(h)) problems.push(`ขาดหัวข้อ "${h}"`);
  if (problems.length) {
    errors += problems.length;
    console.log(`✗ ${f}`);
    for (const p of problems) console.log(`    - ${p}`);
  } else {
    console.log(`✓ ${f}`);
  }
}
console.log(`\nตรวจ ${files.length} ไฟล์ พบปัญหา ${errors} จุด`);
process.exit(errors ? 1 : 0);
