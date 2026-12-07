# Task: participant-list announcement image (Thai), purple style

Reference files in `ref/`:
- `ref-poster-purple.jpg` — our earlier promotional poster for this workshop. Match its look: soft lavender/lilac background with light gradients, white rounded cards, deep purple (#3b1a6b / #4b2283) headings, magenta-to-purple gradient banners (#c2187a -> #5b2a9b), cyan highlight boxes (#7ee8f5), bold modern Thai sans-serif (like Kanit / Prompt), clean and professional.
- `ksu.png`, `eng.png`, `ceai.png` — the REAL logos (university, faculty, centre). Never redraw or imitate logos with the image generator.

## Steps
1. Use your built-in image generation tool to create ONE LANDSCAPE image, ratio about 1.414:1 (half of an A3 sheet = A4 landscape), at the largest landscape size the tool offers.
2. Keep the top strip (about the top 11% of the height) as a plain white rounded bar with NOTHING in it — the real logos go there in step 4.
3. Resize the result to exactly 3508 x 2480 px (high-quality resampling; crop a few pixels if needed to keep the ratio, never distort).
4. With Python + Pillow, paste `ref/ksu.png`, `ref/eng.png`, `ref/ceai.png` into the white top bar, left-aligned in a row, vertically centred, each about 60% of the bar height, keeping their aspect ratio and transparency, with even spacing (similar to the header of the reference poster).
5. Save as `announce-activity1.png`. Do not modify anything in `ref/` or this brief. Delete any temporary files you create.

## Layout and EXACT text (Thai must be spelled exactly as written — every vowel and tone mark)
Left ~62% of the image (text column, on white/lavender cards):
- Small magenta pill badge: `ประกาศรายชื่อ`
- Huge deep-purple headline (2 lines): `ผู้เข้าร่วมอบรม` / `เชิงปฏิบัติการ`
- Cyan highlight bar with bold dark-purple English text: `Build and Launch Productivity App with AI`
- One line under it, purple: `เปลี่ยนงานเอกสารแบบเดิมให้เป็นแอปพร้อมใช้ใน 2 วัน`
- Three small info cards in a row, each with a simple flat icon:
  - calendar icon — big `8–9 ธันวาคม 2569`, small `อังคาร–พุธ`
  - clock icon — big `08.30–16.30 น.`, small `ลงทะเบียน 08.30 น.`
  - location pin icon — big `ห้องปัญญาประดิษฐ์ประยุกต์`, small `คณะวิศวกรรมศาสตร์ฯ มหาวิทยาลัยกาฬสินธุ์`
- A wide magenta-to-purple gradient banner with white text: `ผู้เข้าอบรมนำโน้ตบุ๊กและงานเอกสาร 1 งานมาด้วย`

Right ~38% of the image:
- A friendly illustration in the same purple palette: a laptop showing a simple web-app dashboard (charts, form) and a smartphone beside it, with a big check-mark badge — suggesting "you are on the list". No people, no third-party logos, no readable text inside the screens.
- Below the illustration, a white rounded card containing:
  - text: `ตรวจสอบรายชื่อได้ที่` (bold purple)
  - an EMPTY square placeholder (white, thin dashed purple border, about 22% of image height on each side) — absolutely no QR pattern, no text, no icon inside it. A real QR code will be pasted there later.
  - small text under it: `สแกน QR Code หรือคลิกลิงก์ในโพสต์`

No other text anywhere. No watermark. Keep generous margins; nothing may touch the edges.

When done, print the file name, its pixel size, and the pixel box (left, top, right, bottom) of the empty QR placeholder in the final 3508x2480 image.
