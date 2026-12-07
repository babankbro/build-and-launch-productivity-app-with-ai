# Dockerfile = สูตรสำหรับสร้าง image (แอป + ทุกอย่างที่แอปต้องใช้ รวมเป็นชุดเดียว)
FROM node:24-alpine

WORKDIR /app

# 1) ติดตั้ง library ตาม package.json ก่อน (Docker จะจำขั้นนี้ไว้ ถ้าไฟล์ไม่เปลี่ยนก็ไม่ต้องติดตั้งใหม่)
COPY package*.json ./
RUN npm ci --omit=dev

# 2) คัดลอกโค้ดของแอป
COPY . .

# 3) ค่าตั้งต้นของแอป (เปลี่ยนได้ตอนรัน) ฐานข้อมูลเก็บที่ /app/data ซึ่งต้องผูกกับ volume เพื่อไม่ให้ข้อมูลหาย
ENV PORT=3000 DB_PATH=/app/data/app.db
EXPOSE 3000

CMD ["node", "server.js"]
