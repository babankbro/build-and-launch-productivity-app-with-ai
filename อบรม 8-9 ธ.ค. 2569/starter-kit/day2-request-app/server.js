// Backend (ฝั่งเซิร์ฟเวอร์) เขียนด้วย Node.js + Express
// หน้าที่: 1) ส่งไฟล์หน้าเว็บในโฟลเดอร์ public ให้เบราว์เซอร์  2) เปิด API รับ-ส่งข้อมูล  3) อ่าน-เขียนฐานข้อมูล SQLite
const express = require('express');
const fs = require('node:fs');
const path = require('node:path');
const { DatabaseSync } = require('node:sqlite'); // SQLite ที่มากับ Node.js (รุ่น 22.13 ขึ้นไป) ไม่ต้องติดตั้งเพิ่ม

// ค่าที่เปลี่ยนตามสภาพแวดล้อม อ่านจาก environment variable (ไม่เขียนรหัสผ่านไว้ในโค้ด)
const PORT = process.env.PORT || 3000;
const DB_PATH = process.env.DB_PATH || path.join(__dirname, 'data', 'app.db');
const ADMIN_KEY = process.env.ADMIN_KEY || '';

const TYPES = ['อุปกรณ์', 'อาคารสถานที่', 'ระบบสารสนเทศ', 'เอกสารและแบบฟอร์ม'];
const STATUSES = ['รับเรื่อง', 'กำลังดำเนินการ', 'ปิดงาน'];

// ---------- ฐานข้อมูล ----------
fs.mkdirSync(path.dirname(DB_PATH), { recursive: true });
const db = new DatabaseSync(DB_PATH);
db.exec(`
  CREATE TABLE IF NOT EXISTS requests (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    ref          TEXT NOT NULL UNIQUE,          -- เลขอ้างอิง ห้ามซ้ำ
    submitted_at TEXT NOT NULL,                 -- วันที่ส่ง รูปแบบ YYYY-MM-DD
    unit         TEXT NOT NULL,                 -- หน่วยงาน
    type         TEXT NOT NULL,                 -- ประเภทคำขอ
    title        TEXT NOT NULL,                 -- หัวข้อ
    detail       TEXT NOT NULL DEFAULT '',      -- รายละเอียด
    status       TEXT NOT NULL DEFAULT 'รับเรื่อง',
    closed_at    TEXT NOT NULL DEFAULT '',      -- วันที่ปิดงาน
    satisfaction TEXT NOT NULL DEFAULT ''
  )
`);

// นำเข้าข้อมูลตั้งต้นจากไฟล์ CSV ของวันที่ 1 (ทำครั้งเดียวตอนฐานข้อมูลยังว่าง)
function seedFromCsv() {
  const file = path.join(__dirname, 'seed', 'service-requests.csv');
  if (db.prepare('SELECT COUNT(*) AS n FROM requests').get().n > 0 || !fs.existsSync(file)) return;
  const lines = fs.readFileSync(file, 'utf8').replace(/^﻿/, '').trim().split(/\r?\n/).slice(1);
  const insert = db.prepare(`INSERT INTO requests (ref, submitted_at, unit, type, title, status, closed_at, satisfaction)
                             VALUES (?, ?, ?, ?, ?, ?, ?, ?)`);
  db.exec('BEGIN');
  for (const line of lines) insert.run(...line.split(',')); // ชุดข้อมูลตัวอย่างไม่มีเครื่องหมายจุลภาคในข้อความ
  db.exec('COMMIT');
  console.log(`นำเข้าข้อมูลตั้งต้น ${lines.length} รายการ`);
}
seedFromCsv();

const today = () => new Date().toLocaleDateString('sv-SE', { timeZone: 'Asia/Bangkok' }); // YYYY-MM-DD ตามเวลาไทย
function nextRef() {
  const year = Number(today().slice(0, 4)) + 543;
  const prefix = `REQ-${year}-`;
  const last = db.prepare('SELECT ref FROM requests WHERE ref LIKE ? ORDER BY ref DESC LIMIT 1').get(prefix + '%');
  return prefix + String(last ? Number(last.ref.slice(prefix.length)) + 1 : 1).padStart(4, '0');
}

// ---------- เว็บเซิร์ฟเวอร์และ API ----------
const app = express();
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

app.get('/api/health', (req, res) => res.json({ ok: true }));
app.get('/api/options', (req, res) => res.json({ types: TYPES, statuses: STATUSES }));

// อ่านรายการ (ค้นหาด้วยเลขอ้างอิงหรือคำในหัวข้อ และกรองตามประเภท/สถานะได้)
app.get('/api/requests', (req, res) => {
  const { q = '', type = '', status = '' } = req.query;
  const rows = db.prepare(`
    SELECT * FROM requests
    WHERE (? = '' OR ref LIKE '%' || ? || '%' OR title LIKE '%' || ? || '%')
      AND (? = '' OR type = ?) AND (? = '' OR status = ?)
    ORDER BY submitted_at DESC, id DESC
  `).all(q, q, q, type, type, status, status);
  res.json(rows);
});

// เพิ่มคำขอใหม่ (ตรวจข้อมูลฝั่งเซิร์ฟเวอร์เสมอ แม้หน้าเว็บจะตรวจแล้ว)
app.post('/api/requests', (req, res) => {
  const body = req.body || {};
  const title = String(body.title || '').trim();
  const unit = String(body.unit || '').trim();
  const detail = String(body.detail || '').trim();
  const missing = [];
  if (!title) missing.push('หัวข้อ');
  if (!unit) missing.push('หน่วยงาน');
  if (!TYPES.includes(body.type)) missing.push('ประเภทคำขอ');
  if (missing.length) return res.status(400).json({ error: 'กรุณากรอก: ' + missing.join(', ') });
  if (title.length > 200 || unit.length > 200 || detail.length > 2000) return res.status(400).json({ error: 'ข้อความยาวเกินกำหนด' });
  const ref = nextRef();
  db.prepare('INSERT INTO requests (ref, submitted_at, unit, type, title, detail) VALUES (?, ?, ?, ?, ?, ?)')
    .run(ref, today(), unit, body.type, title, detail);
  res.status(201).json(db.prepare('SELECT * FROM requests WHERE ref = ?').get(ref));
});

// เปลี่ยนสถานะ (เฉพาะเจ้าหน้าที่ที่มีรหัสเจ้าหน้าที่)
app.patch('/api/requests/:id', (req, res) => {
  if (!ADMIN_KEY || req.get('x-admin-key') !== ADMIN_KEY) return res.status(401).json({ error: 'รหัสเจ้าหน้าที่ไม่ถูกต้อง' });
  const status = (req.body || {}).status;
  if (!STATUSES.includes(status)) return res.status(400).json({ error: 'สถานะไม่ถูกต้อง' });
  const closedAt = status === 'ปิดงาน' ? today() : '';
  const result = db.prepare('UPDATE requests SET status = ?, closed_at = ? WHERE id = ?').run(status, closedAt, Number(req.params.id));
  if (!result.changes) return res.status(404).json({ error: 'ไม่พบรายการ' });
  res.json(db.prepare('SELECT * FROM requests WHERE id = ?').get(Number(req.params.id)));
});

app.listen(PORT, () => console.log(`เปิดเว็บได้ที่ http://localhost:${PORT}`));
