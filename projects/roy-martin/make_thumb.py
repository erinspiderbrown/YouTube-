"""Roy Martin thumbnail: real B&W photo of Roy in the USA vest (1988, from the Dallas ISD Hall of Fame film), face right,
cream Bebas line left on a dark gradient (the clean 'WHERE DID SHE GO?' layout that has the channel's best CTR), copper record line."""
import sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import thumb_downfall as T
W, H = 1920, 1080
ph = Image.open(sys.argv[1]).convert("RGB"); out = sys.argv[2] if len(sys.argv) > 2 else "."
g = ImageOps.autocontrast(ImageOps.grayscale(ph.filter(ImageFilter.MedianFilter(3))), cutoff=1)
fw = int(ph.width * H / ph.height); g = g.resize((fw, H), Image.LANCZOS)
g = g.point(lambda v: int(255 * (v / 255) ** 0.85)); g = ImageEnhance.Contrast(g).enhance(1.2).filter(ImageFilter.UnsharpMask(2, 80, 2))
a = np.asarray(g).astype(np.float32) / 255
tone = np.stack([a * 1.04, a * 1.0, a * 0.93], -1) * 255   # warm bone tone
cv = np.zeros((H, W, 3), np.float32); x0 = W - fw
cv[:, x0:] = tone[:, :W - x0]
x = np.arange(W, dtype=np.float32); gx = np.clip((x - x0 - 40) / 420, 0, 1) ** 1.2
y = np.arange(H, dtype=np.float32); v = 1 - 0.3 * ((y - H / 2) / (H / 2)) ** 2
cv = cv * gx[None, :, None] * v[:, None, None]
cv[..., 2] += (1 - gx[None, :]) * 14; cv[..., 1] += (1 - gx[None, :]) * 6   # navy in the shadow side
cv = Image.fromarray(cv.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"; cream = (246, 238, 222, 255); copper = (226, 136, 66, 255)
for t, yy in (("AMERICA", 170), ("FORGOT HIM", 420)):
    T.paste_shadow(cv, T.text_img(t, F, 260, cream), (64, yy), 16, 0.85, (5, 8))
T.paste_shadow(cv, T.text_img("20.13 · HIS RECORD LASTED 31 YEARS", F, 74, copper), (72, 700), 10, 0.8, (3, 5))
cv.convert("RGB").save(f"{out}/thumbnail_HD.jpg", quality=95)
cv.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{out}/thumbnail.jpg", quality=93); print("ok")
