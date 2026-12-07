# Task: landscape backdrop poster (Thai) for the training room screen, purple style

This image is shown full-screen on the projector / LED wall behind the speakers during the workshop on 8–9 December 2569, so it must read clearly from the back of a room: few words, very large type, strong contrast.

Reference files in `ref/`:
- `ref-poster-purple.jpg` — our promotional poster for this same workshop. Match its look: soft lavender/lilac background with light gradients, white rounded cards, deep purple (#3b1a6b / #4b2283) headings, magenta-to-purple gradient banners (#c2187a -> #5b2a9b), cyan highlight boxes (#7ee8f5), bold modern Thai sans-serif (like Kanit / Prompt), clean and professional.
- `ksu.png`, `eng.png`, `ceai.png` — the REAL logos (university, faculty, centre). Never redraw or imitate logos with the image generator.

## Steps
1. Use your built-in image generation tool to create ONE LANDSCAPE image, ratio 16:9 (or the closest wide landscape size the tool offers), at the largest size available.
2. Keep the top strip (about the top 12% of the height) as a plain white rounded bar with NOTHING in it — the real logos go there in step 4.
3. Resize/crop the result to exactly 3840 x 2160 px (high-quality resampling; crop a little from the left/right or top/bottom if needed to reach 16:9, never distort, never cut any text).
4. With Python + Pillow, paste `ref/ksu.png`, `ref/eng.png`, `ref/ceai.png` into the white top bar, centred as a row, vertically centred, each about 62% of the bar height, keeping aspect ratio and transparency, with even spacing.
5. Save as `backdrop-activity1-en-16x9.png`, and also save a 1920 x 1080 JPEG copy (quality 92) as `backdrop-activity1-en-16x9-1080p.jpg`. Do not modify anything in `ref/` or this brief. Delete any temporary files you create.

## Layout and EXACT text (Thai must be spelled exactly as written — every vowel and tone mark)
Left ~60% of the image (text column):
- Small magenta pill badge: `อบรมเชิงปฏิบัติการ`
- Huge deep-purple headline in ENGLISH, 2 lines, the biggest text on the image: `Build and Launch` / `Productivity App with AI`  (the words `Productivity App` in magenta). This English title must be clearly the most prominent element.
- Cyan highlight bar with bold dark-purple THAI text, one line, clearly smaller than the English headline: `เปลี่ยนงานเอกสารแบบเดิม ให้เป็นแอปพร้อมใช้ใน 2 วัน`
- Three info cards in a row, each with a simple flat icon:
  - calendar icon — big `8–9 ธันวาคม 2569`, small `อังคาร–พุธ`
  - clock icon — big `08.30–16.30 น.`, small `ลงทะเบียน 08.30 น.`
  - location pin icon — big `ห้องปัญญาประดิษฐ์ประยุกต์`, small `ศูนย์ความเป็นเลิศปัญญาประดิษฐ์ประยุกต์`
- A wide magenta-to-purple gradient banner with white text: `ยินดีต้อนรับผู้เข้าอบรมทุกท่าน`

Right ~40% of the image:
- A friendly illustration in the same purple palette: a stack of paper forms and a folder on the left turning (soft arrow / flow of light) into a laptop showing a simple web-app dashboard (bar chart, line chart, a form) with a smartphone beside it. No people, no third-party logos, no readable text inside the screens or on the papers.

Bottom strip (full width, small, deep purple text on a white rounded bar), one line:
`โครงการบริการวิชาการเพื่อการเรียนรู้ตลอดชีวิตด้านปัญญาประดิษฐ์ประยุกต์ · คณะวิศวกรรมศาสตร์และเทคโนโลยีอุตสาหกรรม มหาวิทยาลัยกาฬสินธุ์`

No other text anywhere. No QR code. No watermark. Keep generous margins; nothing may touch the edges.

When done, print the two file names and their pixel sizes.
