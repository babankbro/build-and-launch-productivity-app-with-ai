// JavaScript = ภาษาที่ทำให้หน้าเว็บ "ทำงาน" (อ่านข้อมูล คำนวณ KPI วาดกราฟ ตอบสนองตัวกรอง)
// ไฟล์นี้ใช้ได้ทั้งวันที่ 1 (อ่านจากไฟล์ CSV) และวันที่ 2 (อ่านจากฐานข้อมูลผ่าน API)
// โดยหน้า HTML กำหนดแหล่งข้อมูลไว้ในตัวแปร window.DATA_SOURCE

const THAI_HEADERS = {
  'เลขอ้างอิง': 'ref', 'วันที่ส่ง': 'submitted_at', 'หน่วยงาน': 'unit', 'ประเภทคำขอ': 'type',
  'หัวข้อ': 'title', 'สถานะ': 'status', 'วันที่ปิดงาน': 'closed_at', 'ความพึงพอใจ': 'satisfaction',
};
const MONTHS = ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.', 'ส.ค.', 'ก.ย.', 'ต.ค.', 'พ.ย.', 'ธ.ค.'];
const STATUSES = ['รับเรื่อง', 'กำลังดำเนินการ', 'ปิดงาน'];
const charts = {};
let allRows = [];

async function loadRows() {
  const src = window.DATA_SOURCE;
  if (src.kind === 'api') {
    const res = await fetch(src.url);            // วันที่ 2: ขอข้อมูลจากเซิร์ฟเวอร์ (ได้ JSON กลับมา)
    return res.json();
  }
  const text = await (await fetch(src.url)).text(); // วันที่ 1: อ่านไฟล์ CSV
  const parsed = Papa.parse(text.replace(/^﻿/, ''), { header: true, skipEmptyLines: true });
  return parsed.data.map((r) => {
    const row = {};
    for (const [th, key] of Object.entries(THAI_HEADERS)) row[key] = (r[th] ?? '').trim();
    return row;
  });
}

function daysBetween(a, b) { return Math.round((new Date(b) - new Date(a)) / 86400000); }
function monthLabel(ym) { const [y, m] = ym.split('-').map(Number); return `${MONTHS[m - 1]} ${String(y + 543).slice(2)}`; }
function countBy(rows, key) {
  const out = new Map();
  for (const r of rows) out.set(r[key], (out.get(r[key]) || 0) + 1);
  return out;
}

function fillSelect(id, values) {
  const el = document.getElementById(id);
  for (const v of values) el.add(new Option(v, v));
  el.addEventListener('change', render);
}

function drawChart(id, type, labels, data, horizontal) {
  charts[id]?.destroy();
  const css = getComputedStyle(document.documentElement);
  const series = css.getPropertyValue('--series').trim();
  const grid = css.getPropertyValue('--grid').trim();
  const valueAxis = { beginAtZero: true, ticks: { precision: 0, color: '#666' }, grid: { color: grid }, border: { display: false } };
  const labelAxis = { ticks: { color: '#666' }, grid: { display: false }, border: { color: '#c2c2c2' } };
  charts[id] = new Chart(document.getElementById(id), {
    type,
    data: {
      labels,
      datasets: [{
        label: 'จำนวนคำขอ', data,
        backgroundColor: series, borderColor: series, borderWidth: type === 'line' ? 2 : 0,
        borderRadius: 4, maxBarThickness: 28, pointRadius: 0, pointHoverRadius: 5, pointHitRadius: 16, tension: 0,
      }],
    },
    options: {
      maintainAspectRatio: false,
      indexAxis: horizontal ? 'y' : 'x',
      interaction: { mode: 'index', intersect: false },
      plugins: { legend: { display: false } },
      scales: horizontal ? { x: valueAxis, y: labelAxis } : { x: labelAxis, y: valueAxis },
    },
  });
}

function render() {
  const type = document.getElementById('f-type').value;
  const unit = document.getElementById('f-unit').value;
  const rows = allRows.filter((r) => (!type || r.type === type) && (!unit || r.unit === unit));

  // ---- สูตร KPI (ต้องตรงกับที่ตกลงไว้ในพิมพ์เขียว) ----
  const closed = rows.filter((r) => r.status === 'ปิดงาน');
  const pending = rows.length - closed.length;                       // งานค้าง = ยังไม่ปิดงาน
  const closedPct = rows.length ? Math.round((closed.length / rows.length) * 100) : 0;
  const withDates = closed.filter((r) => r.closed_at);
  const avgDays = withDates.length
    ? (withDates.reduce((s, r) => s + daysBetween(r.submitted_at, r.closed_at), 0) / withDates.length).toFixed(1) : '–';
  document.getElementById('k-total').textContent = rows.length.toLocaleString();
  document.getElementById('k-pending').textContent = pending.toLocaleString();
  document.getElementById('k-closed').textContent = closedPct + '%';
  document.getElementById('k-days').textContent = avgDays;

  // ---- กราฟ ----
  const byMonth = countBy(rows.map((r) => ({ m: r.submitted_at.slice(0, 7) })), 'm');
  const months = [...byMonth.keys()].sort();
  drawChart('c-month', 'line', months.map(monthLabel), months.map((m) => byMonth.get(m)));
  const byType = [...countBy(rows, 'type')].sort((a, b) => b[1] - a[1]);
  drawChart('c-type', 'bar', byType.map((x) => x[0]), byType.map((x) => x[1]), true);
  const byStatus = countBy(rows, 'status');
  drawChart('c-status', 'bar', STATUSES, STATUSES.map((s) => byStatus.get(s) || 0), true);

  // ---- ตาราง (ให้ตรวจตัวเลขย้อนกลับได้) ----
  const latest = [...rows].sort((a, b) => b.submitted_at.localeCompare(a.submitted_at) || b.ref.localeCompare(a.ref)).slice(0, 10);
  document.getElementById('t-latest').replaceChildren(...latest.map((r) => {
    const tr = document.createElement('tr');
    for (const v of [r.ref, r.submitted_at, r.unit, r.type, r.title, r.status]) tr.append(Object.assign(document.createElement('td'), { textContent: v }));
    return tr;
  }));
  document.getElementById('note').textContent = `แสดง ${rows.length.toLocaleString()} จาก ${allRows.length.toLocaleString()} รายการ`;
}

loadRows().then((rows) => {
  allRows = rows;
  fillSelect('f-type', [...new Set(rows.map((r) => r.type))].sort());
  fillSelect('f-unit', [...new Set(rows.map((r) => r.unit))].sort());
  render();
}).catch((err) => {
  document.getElementById('note').textContent =
    'โหลดข้อมูลไม่สำเร็จ: ' + err.message + ' (ถ้าเปิดไฟล์ด้วยการดับเบิลคลิก ให้เปิดผ่านเว็บเซิร์ฟเวอร์แทน เช่น npx serve)';
});
