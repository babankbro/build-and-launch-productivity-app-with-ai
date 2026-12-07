import fs from "node:fs";
import path from "node:path";
import siteJson from "../../content/site.json";

/** ข้อมูลหน่วยงาน แก้ได้ที่ content/site.json */
export const SITE = siteJson;

const ROOT = path.join(process.cwd(), "content");
const SERVICES_DIR = path.join(ROOT, "services");

export interface ServiceMeta {
  slug: string; // ชื่อไฟล์ (ภาษาอังกฤษ) ใช้เป็นที่อยู่หน้า เช่น /service/room-booking
  title: string;
  category: string;
  summary: string;
  time: string; // ระยะเวลาดำเนินการ
  contact: string;
  order: number;
  keywords: string[];
}

export interface Service {
  meta: ServiceMeta;
  body: string; // markdown
}

/** แยกส่วนหัว (ระหว่าง --- สองบรรทัด) ออกจากเนื้อหา markdown */
function parseFrontmatter(raw: string): { data: Record<string, string>; body: string } {
  const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/.exec(raw.replace(/^﻿/, ""));
  if (!m) return { data: {}, body: raw };
  const data: Record<string, string> = {};
  for (const line of m[1].split(/\r?\n/)) {
    const i = line.indexOf(":");
    if (i > 0) data[line.slice(0, i).trim()] = line.slice(i + 1).trim();
  }
  return { data, body: m[2] };
}

export function getServiceSlugs(): string[] {
  return fs
    .readdirSync(SERVICES_DIR)
    .filter((f) => f.endsWith(".md"))
    .map((f) => f.replace(/\.md$/, ""));
}

export function getService(slug: string): Service | null {
  const file = path.join(SERVICES_DIR, `${slug}.md`);
  if (!fs.existsSync(file)) return null;
  const { data, body } = parseFrontmatter(fs.readFileSync(file, "utf8"));
  return {
    meta: {
      slug,
      title: data.title ?? slug,
      category: data.category ?? "ทั่วไป",
      summary: data.summary ?? "",
      time: data.time ?? "-",
      contact: data.contact ?? "-",
      order: Number(data.order ?? 99),
      keywords: (data.keywords ?? "")
        .split(",")
        .map((k) => k.trim())
        .filter(Boolean),
    },
    body,
  };
}

/** บริการทั้งหมด เรียงตาม order แล้วตามชื่อ */
export function getAllServices(): Service[] {
  return getServiceSlugs()
    .map(getService)
    .filter((s): s is Service => s !== null)
    .sort((a, b) => a.meta.order - b.meta.order || a.meta.title.localeCompare(b.meta.title, "th"));
}

export function getAllServiceMeta(): ServiceMeta[] {
  return getAllServices().map((s) => s.meta);
}

export function getFaq(): string {
  const file = path.join(ROOT, "faq.md");
  return fs.existsSync(file) ? fs.readFileSync(file, "utf8") : "";
}

/** หัวข้อ `## ` หรือ `### ` ในเนื้อหา ใช้ทำดัชนีค้นหา */
export function getHeadings(md: string, level: 2 | 3): string[] {
  const re = level === 2 ? /^## (.+)$/gm : /^### (.+)$/gm;
  return [...md.matchAll(re)].map((m) => m[1].trim());
}

export interface SearchItem {
  title: string;
  sub: string;
  url: string;
  kind: "service" | "keyword" | "faq" | "page";
  text: string; // ข้อความที่ใช้ค้น (ไม่แสดง)
}

/** ดัชนีค้นหาแบบ static สร้างตอน build แล้วส่งให้ช่องค้นหา (Ctrl+K) */
export function buildSearchIndex(): SearchItem[] {
  const items: SearchItem[] = [];
  for (const { meta, body } of getAllServices()) {
    const url = `/service/${meta.slug}/`;
    items.push({ title: meta.title, sub: `${meta.category} · ${meta.summary}`, url, kind: "service", text: body });
    for (const k of meta.keywords) items.push({ title: k, sub: `คำค้น · ${meta.title}`, url, kind: "keyword", text: "" });
    for (const q of getHeadings(body, 3)) items.push({ title: q, sub: `คำถามพบบ่อย · ${meta.title}`, url, kind: "faq", text: "" });
  }
  for (const q of getHeadings(getFaq(), 2)) items.push({ title: q, sub: "คำถามพบบ่อยทั่วไป", url: "/faq/", kind: "faq", text: "" });
  items.push({
    title: "ติดต่อหน่วยงาน",
    sub: `${SITE.phone} · ${SITE.hours}`,
    url: "/contact/",
    kind: "page",
    text: `${SITE.email} ${SITE.location}`,
  });
  return items;
}
