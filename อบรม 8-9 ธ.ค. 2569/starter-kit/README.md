# ชุดต้นแบบ (starter kit)

ชุดเฉลยที่รันได้จริงสำหรับวิทยากรสาธิต และให้ผู้เรียนที่ทำไม่ทันคัดลอกไปทำต่อ ใช้ข้อมูลจำลองทั้งหมด

| โฟลเดอร์ | คืออะไร | ใช้ในใบงาน |
|---|---|---|
| `data/` | คำขอบริการจำลอง 240 รายการ เป็น `.csv` (UTF-8) และ `.xlsx` | 1.1, 1.6 |
| `day1-dashboard/` | dashboard แบบ static: HTML + CSS + JavaScript อ่านไฟล์ CSV | 1.3–1.5 |
| `day2-request-app/` | แบบฟอร์ม + หน้าเจ้าหน้าที่ + dashboard + ฐานข้อมูล SQLite + Docker | 2.1–2.6 |

## วันที่ 1 · day1-dashboard

เปิด PowerShell ในโฟลเดอร์ `day1-dashboard` แล้วรัน

```powershell
npx serve
```

เปิด `http://localhost:3000` นำขึ้น Vercel ได้โดย push โฟลเดอร์นี้ขึ้น GitHub แล้ว import ที่ vercel.com ไม่ต้องตั้งค่าเพิ่ม

ตัวเลขที่ถูกต้องเมื่อไม่กรอง: คำขอทั้งหมด 240 · งานค้าง 47 · อัตราปิดงาน 80% · วันเฉลี่ยที่ใช้ปิดงาน 3.4

## วันที่ 2 · day2-request-app

**รันด้วย Docker** คัดลอก `.env.example` เป็น `.env` ตั้ง `ADMIN_KEY` แล้วรัน

```powershell
docker compose up -d --build
```

เปิด `http://localhost:3000` (ถ้าพอร์ตชน ตั้ง `APP_PORT` ใน `.env`) หยุดด้วย `docker compose down` ล้างข้อมูลทั้งหมดด้วย `docker compose down -v`

**รันด้วย Node.js โดยตรง** (ต้องเป็น v22.13 ขึ้นไป)

```powershell
npm install
```

```powershell
$env:ADMIN_KEY = "รหัสของคุณ"; node server.js
```

| หน้า | ที่อยู่ |
|---|---|
| ส่งคำขอ | `/` |
| เจ้าหน้าที่ (ค้นหา เปลี่ยนสถานะ ต้องใส่รหัสเจ้าหน้าที่) | `/staff.html` |
| Dashboard | `/dashboard.html` |
| API | `GET /api/requests` · `POST /api/requests` · `PATCH /api/requests/:id` · `GET /api/health` |

ค่าที่ตั้งได้ผ่าน environment variable: `PORT` (ค่าเริ่มต้น 3000) · `DB_PATH` (ใน Docker คือ `/app/data/app.db`) · `ADMIN_KEY` (ถ้าไม่ตั้ง จะเปลี่ยนสถานะไม่ได้)

ข้อจำกัดของชุดต้นแบบ: ใช้รหัสเจ้าหน้าที่ร่วมกันแทนการเข้าสู่ระบบรายคน ไม่มีการจำกัดจำนวนคำขอ และยังไม่มีการสำรองข้อมูล เหมาะกับการสาธิตด้วยข้อมูลจำลองเท่านั้น
