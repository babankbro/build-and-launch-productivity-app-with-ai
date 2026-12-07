# Task: landscape backdrop poster (Thai) for the training room screen, blue + maroon style (colours of the CEAi logo)

This image is shown full-screen on the projector / LED wall behind the speakers during the workshop on 8–9 December 2569, so it must read clearly from the back of a room: few words, very large type, strong contrast.

Reference files in `ref/`:
- `ref-tone-blue-maroon.jpg` — a frame from our video for this workshop. Match its COLOUR TONE only (not its layout): very light, almost white background with soft sky-blue flowing wave shapes in the corners and a small maroon accent; white rounded cards with thin blue borders; headings in dark navy (#12304f); CEAi blue (#2d9cdb, darker #1b6ca8) for bars and badges; maroon / ox-blood red (#8e1b1b) for accents and highlight words. Bold modern Thai sans-serif (like Kanit / Prompt), clean and professional. Absolutely no purple, violet, pink or magenta anywhere.
- `ksu.png`, `eng.png`, `ceai.png` — the REAL logos (university, faculty, centre). Never redraw or imitate logos with the image generator.

## Steps
1. Use your built-in image generation tool to create ONE LANDSCAPE image, ratio 16:9 (or the closest wide landscape size the tool offers), at the largest size available.
2. Keep the top strip (about the top 12% of the height) as a plain white rounded bar with NOTHING in it — the real logos go there in step 4.
3. Resize/crop the result to exactly 3840 x 2160 px (high-quality resampling; crop a little from the left/right or top/bottom if needed to reach 16:9, never distort, never cut any text).
4. With Python + Pillow, paste `ref/ksu.png`, `ref/eng.png`, `ref/ceai.png` into the white top bar, centred as a row, vertically centred, each about 62% of the bar height, keeping aspect ratio and transparency, with even spacing.
5. Save as `backdrop-activity1-blue-en-16x9.png`, and also save a 1920 x 1080 JPEG copy (quality 92) as `backdrop-activity1-blue-en-16x9-1080p.jpg`. Do not modify anything in `ref/` or this brief. Delete any temporary files you create.

## Layout and EXACT text (Thai must be spelled exactly as written — every vowel and tone mark)
Left ~60% of the image (text column):
- Small maroon (#8e1b1b) pill badge with white text: `อบรมเชิงปฏิบัติการ`
- Huge dark-navy headline in ENGLISH, 2 lines, the biggest text on the image: `Build and Launch` / `Productivity App with AI`  (the words `Productivity App` in maroon #8e1b1b). This English title must be clearly the most prominent element.
- Blue (#1b6ca8) bar with bold white THAI text, one line, clearly smaller than the English headline: `เปลี่ยนงานเอกสารแบบเดิม ให้เป็นแอปพร้อมใช้ใน 2 วัน`
- Three info cards in a row, each with a simple flat icon:
  - calendar icon — big `8–9 ธันวาคม 2569`, small `อังคาร–พุธ`
  - clock icon — big `08.30–16.30 น.`, small `ลงทะเบียน 08.30 น.`
  - location pin icon — big `ห้องปัญญาประดิษฐ์ประยุกต์`, small `ศูนย์ความเป็นเลิศปัญญาประดิษฐ์ประยุกต์`
- A wide blue-to-maroon gradient banner (#1b6ca8 -> #8e1b1b) with white text: `ยินดีต้อนรับผู้เข้าอบรมทุกท่าน`

Right ~40% of the image:
- A friendly illustration in the same blue and maroon palette: a stack of paper forms and a folder on the left turning (soft arrow / flow of light) into a laptop showing a simple web-app dashboard (bar chart, line chart, a form) with a smartphone beside it. No people, no third-party logos, no readable text inside the screens or on the papers.

Bottom strip (full width, small, dark navy text on a white rounded bar), one line:
`โครงการบริการวิชาการเพื่อการเรียนรู้ตลอดชีวิตด้านปัญญาประดิษฐ์ประยุกต์ · คณะวิศวกรรมศาสตร์และเทคโนโลยีอุตสาหกรรม มหาวิทยาลัยกาฬสินธุ์`

No other text anywhere. No QR code. No watermark. Keep generous margins; nothing may touch the edges.

When done, print the two file names and their pixel sizes.
