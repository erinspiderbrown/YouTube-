"""Nelloms thumbnail: real 1990 ESPN interview frame (age 18, Keebler International), upscaled (bytedance 2k), cool B&W grade,
face right, cream Bebas question left on dark gradient (Tuohy 'WHERE DID SHE GO?' layout, the channel's best CTR)."""
import sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import thumb_downfall as T
W, H = 1920, 1080
ph = Image.open(sys.argv[1]).convert("RGB")
out = sys.argv[2] if len(sys.argv) > 2 else "."
ph = ph.filter(ImageFilter.MedianFilter(3))
g = ImageOps.grayscale(ph); g = ImageOps.autocontrast(g, cutoff=1)
fw = int(ph.width * H / ph.height); g = g.resize((fw, H), Image.LANCZOS)
g = g.point(lambda v: int(255*(v/255)**0.78)); g = ImageEnhance.Contrast(g).enhance(1.18).filter(ImageFilter.UnsharpMask(2, 70, 2))
a = np.asarray(g).astype(np.float32) / 255
tone = np.stack([a * 0.97, a * 1.0, a * 1.06], -1) * 255   # slight cool steel tone
cv = np.zeros((H, W, 3), np.float32)
x0 = 560; cv[:, x0:] = tone[:, :W - x0]
x = np.arange(W, dtype=np.float32); gx = np.clip((x - 580) / 560, 0, 1) ** 1.3
y = np.arange(H, dtype=np.float32); v = 1 - 0.35 * ((y - H / 2) / (H / 2)) ** 2
cv = cv * gx[None, :, None] * v[:, None, None]
cv = Image.fromarray(cv.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"; cream = (246, 238, 222, 255); red = (214, 40, 40, 255)
for t, yy, c in (("WHERE DID", 230, cream), ("HE GO?", 450, cream)):
    T.paste_shadow(cv, T.text_img(t, F, 250, c), (60, yy), 16, 0.85, (5, 8))
T.paste_shadow(cv, T.text_img("AMERICA'S BEST · 1990", F, 78, red), (68, 720), 10, 0.8, (3, 5))
cv.convert("RGB").save(f"{out}/thumbnail_HD.jpg", quality=95)
cv.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{out}/thumbnail.jpg", quality=93); print("ok")
