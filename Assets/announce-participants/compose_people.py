"""Replace the right-hand illustration of announce-activity1.png with people-panel.png
(rounded white-framed photo card). Writes announce-activity1-people.png."""
from PIL import Image, ImageDraw, ImageFilter

im = Image.open("announce-activity1.png").convert("RGB")
panel = Image.open("people-panel.png").convert("RGB")

L, T, R, B = 2100, 330, 3457, 1275          # photo card box in the 3508x2480 image
BORDER, RADIUS = 14, 52

# 1) erase leftovers of the old illustration just left of the card (row-wise background fill)
px = im.load()
for y in range(T, B + 5):
    src_x = 2062 if y < 895 else 1985        # sample plain background beside the headline
    c = px[src_x, y]
    for x in range(src_x + 1, L + 2):
        px[x, y] = c
# soften the filled strips, never touching the headline glyphs (which end at x ~2052 above y 895)
for strip in ((2058, T, L + 2, 895), (1975, 895, L + 2, B + 5)):
    im.paste(im.crop(strip).filter(ImageFilter.GaussianBlur(6)), strip[:2])

# 2) drop shadow
W, H = R - L, B - T
shadow = Image.new("L", im.size, 0)
ImageDraw.Draw(shadow).rounded_rectangle((L + 6, T + 18, R + 6, B + 18), RADIUS, fill=110)
shadow = shadow.filter(ImageFilter.GaussianBlur(22))
im = Image.composite(Image.new("RGB", im.size, (91, 42, 155)), im, shadow)

# 3) white frame + photo (cover-crop the panel to the inner box)
ImageDraw.Draw(im).rounded_rectangle((L, T, R, B), RADIUS, fill="white")
iw, ih = W - 2 * BORDER, H - 2 * BORDER
s = max(iw / panel.width, ih / panel.height)
p = panel.resize((round(panel.width * s), round(panel.height * s)), Image.LANCZOS)
ox, oy = (p.width - iw) // 2, (p.height - ih) // 2
p = p.crop((ox, oy, ox + iw, oy + ih))
mask = Image.new("L", (iw, ih), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, iw - 1, ih - 1), RADIUS - BORDER, fill=255)
im.paste(p, (L + BORDER, T + BORDER), mask)

im.save("announce-activity1-people.png")
print("saved", im.size)
