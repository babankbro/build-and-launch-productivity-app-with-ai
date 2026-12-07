# Task: SQUARE version of our participant-list announcement (for social posts)

Reference: `announce-activity1-final.png` is the finished LANDSCAPE version. Make a square version with the SAME style (soft lavender gradient background with light swooshes, white rounded cards with soft shadows, deep purple #3b1a6b headings, magenta->purple gradient banners, cyan #7ee8f5 highlight bar, bold modern Thai sans-serif) and the SAME text, re-arranged for a square canvas.
Other inputs: `ref/ksu.png`, `ref/eng.png`, `ref/ceai.png` (real logos — never redraw logos), `people-panel.png` (the photo to place, 3:2).

## Steps
1. Use your built-in image generation tool to create ONE SQUARE image (1:1, largest square size available) with the layout below. The three SLOTS must be generated EMPTY (see layout).
2. Resize to exactly 2160 x 2160 px (high-quality resampling).
3. With Python + Pillow:
   a. paste the three logos (`ref/ksu.png`, `ref/eng.png`, `ref/ceai.png`) left-aligned in a row inside the empty white header bar, vertically centred, about 60% of the bar height, keeping aspect ratio and transparency, even spacing;
   b. paste `people-panel.png` into the PHOTO SLOT: cover-crop it to the slot's inner area (keep both people's faces fully visible), with rounded corners matching the slot, leaving a thin white frame of the slot visible around it.
4. Save as `announce-activity1-square-base.png`. Do not modify any existing file in this folder or in `ref/`. Delete temporary files you create.

## Layout (top to bottom) and EXACT text — Thai must be spelled exactly as written, every vowel and tone mark
- HEADER SLOT (top ~9%): a plain white rounded bar, completely empty (logos go here).
- Section A (~11%–41%):
  - left ~54%: small magenta pill badge `ประกาศรายชื่อ`; under it the huge deep-purple headline on 2 lines `ผู้เข้าร่วมอบรม` / `เชิงปฏิบัติการ`
  - right ~42%: PHOTO SLOT — a white rounded rectangle with a soft shadow, aspect exactly 3:2, completely EMPTY inside (no picture, no icon, no text).
- Section B (~43%–53%): full-width cyan highlight bar with bold dark-purple English text `Build and Launch Productivity App with AI`; under it one purple line `เปลี่ยนงานเอกสารแบบเดิมให้เป็นแอปพร้อมใช้ใน 2 วัน`
- Section C (~55%–86%):
  - left ~57%: three white horizontal info cards stacked vertically, each with a flat purple icon on the left and two lines of text on the right:
    - calendar icon — big `8–9 ธันวาคม 2569`, small `อังคาร–พุธ`
    - clock icon — big `08.30–16.30 น.`, small `ลงทะเบียน 08.30 น.`
    - location pin icon — big `ห้องปัญญาประดิษฐ์ประยุกต์`, small `คณะวิศวกรรมศาสตร์ฯ มหาวิทยาลัยกาฬสินธุ์`
  - right ~40%: one white rounded card containing, top to bottom: bold purple `ตรวจสอบรายชื่อได้ที่`; a QR SLOT = an EMPTY white square with a thin dashed purple border (about 26% of the image width per side) — absolutely nothing inside it; small purple text `สแกน QR Code หรือคลิกลิงก์ในโพสต์`
- Section D (~88%–96%): full-width magenta->purple gradient banner with white text `ผู้เข้าอบรมนำโน้ตบุ๊กและงานเอกสาร 1 งานมาด้วย`

No other text anywhere, no watermark, nothing touching the edges.

When done, print: the file name and pixel size, and the pixel boxes (left, top, right, bottom) in the final 2160x2160 image of the HEADER bar, the PHOTO SLOT, and the QR SLOT (the dashed square, outer edge).
