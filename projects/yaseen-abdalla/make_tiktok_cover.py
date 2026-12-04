"""TikTok cover (1080x1920) from the user's own thumbnail (user_thumb.png): same photo cropped tight on Yaseen,
its own stadium background extended above, the thumbnail's own 'Confused African' title lifted out and set big in the
top third, the old title and arrow removed from the photo."""
from PIL import Image, ImageFilter, ImageDraw
import numpy as np, cv2

T = Image.open("user_thumb.png").convert("RGB"); W, H = T.size; k = W / 1280      # thumbnail coords x k
a = np.asarray(T).copy()

def box(x0, y0, x1, y1): return int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k)

# 1. lift the title (white + yellow on dark) as an alpha cut-out
tx0, ty0, tx1, ty1 = box(730, 95, 1262, 340)
reg = a[ty0:ty1, tx0:tx1].astype(float)
lum = reg.max(2); alpha = np.clip((lum - 95) / (175 - 95), 0, 1)
aa = alpha.copy(); yy0 = int(290 * k) - ty0; xx0 = int(785 * k) - tx0; aa[yy0:, :xx0] = 0; alpha = aa   # drop the arrow tip
title = Image.fromarray(np.dstack([reg.astype("uint8"), (alpha * 255).astype("uint8")]), "RGBA")

# 2. remove title + arrow from the photo (bright pixels only, so skin and hair stay)
mk = np.zeros(a.shape[:2], np.uint8)
for (x0, y0, x1, y1) in [box(700, 95, 1270, 345), box(650, 285, 770, 360)]:
    r = a[y0:y1, x0:x1].astype(int)
    mk[y0:y1, x0:x1] = ((r.max(2) > 120) & ((r.min(2) > 150) | ((r[..., 0] > 150) & (r[..., 1] > 130) & (r[..., 2] < 110)))) * 255
mk = cv2.dilate(mk, np.ones((9, 9), np.uint8))
clean = Image.fromarray(cv2.inpaint(a, mk, 9, cv2.INPAINT_TELEA))

# 3. tight crop on him, full width of the cover
cx1, cx2 = int(255 * k), int(835 * k)
body = clean.crop((cx1, 0, cx2, H)); s = 1080 / (cx2 - cx1)
body = body.resize((1080, round(H * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
y0 = 1920 - body.height

# 4. extend the top with the photo's own dark stadium (top strip, stretched + blurred)
top = clean.crop(box(880, 330, 1270, 560)).resize((1080, y0 + 300), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
C = Image.new("RGB", (1080, 1920)); C.paste(top, (0, 0))
m = Image.new("L", body.size, 255); d = ImageDraw.Draw(m)
for i in range(300): d.line([(0, i), (body.width, i)], fill=int(255 * (i / 300) ** 1.2))
C.paste(body, (0, y0), m)

# 5. darken the top so the title reads
g = Image.new("L", C.size, 0); dg = ImageDraw.Draw(g)
for y in range(760): dg.line([(0, y), (1080, y)], fill=int(150 * (1 - y / 760)))
C = Image.composite(Image.new("RGB", C.size, (0, 0, 0)), C, g).convert("RGBA")

# 6. the title, big, centred in the top third, soft shadow
tw = 980; title = title.resize((tw, round(title.height * tw / title.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 60, 1))
tx, ty = (1080 - tw) // 2, 150
sh = Image.new("RGBA", title.size, (0, 0, 0, 0)); sh.putalpha(title.split()[3].filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * 0.8)))
C.alpha_composite(sh, (tx + 6, ty + 8)); C.alpha_composite(title, (tx, ty)); C = C.convert("RGB")

# 7. grade: a little contrast, darker edges, light grain
arr = np.asarray(C).astype(float); arr = np.clip((arr - 128) * 1.06 + 128, 0, 255)
yy, xx = np.mgrid[0:1920, 0:1080]; v = 1 - 0.35 * np.clip(((xx - 540) / 620) ** 2 + ((yy - 1050) / 1100) ** 2 - 0.35, 0, 1)
arr *= v[..., None]; arr += np.random.default_rng(1).normal(0, 2.5, (1920, 1080, 1))
Image.fromarray(np.clip(arr, 0, 255).astype("uint8")).save("tiktok_cover.jpg", quality=93)
print("body", body.size, "y0", y0, "title", title.size)
