"""Lolo Jones thumbnail, Roberts style: one real sharp competition photo (Lolo Jones smiling at a meet, Wikimedia Commons,
'Lolo Jones (4328793784).jpg') on the left, background darkened into a dark panel; 3 lines heavy italic on the right,
one giant red word + red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/lolo-jones/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_lolo.jpg").convert("RGB")          # 1920x1280, face ~ (1060, 330)
fx, fy = float(sys.argv[2]) if len(sys.argv) > 2 else 1060, float(sys.argv[3]) if len(sys.argv) > 3 else 360
ph = src.crop((int(fx - 640), 0, int(fx + 360), 1280))
s = 760 / ph.height; ph = ph.resize((int(ph.width * s), 760), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Sharpness(ph).enhance(1.3)
a = np.asarray(ph).astype(float); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
cx, cy = 640 * s, fy * s + 120
r = np.sqrt(((xx - cx) / (a.shape[1] * 0.42)) ** 2 + ((yy - cy) / (a.shape[0] * 0.75)) ** 2)
a = a * np.clip(1.30 - 0.95 * r, 0.12, 1.0)[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), (10, 10, 14))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(220): md.line([(ph.width - 1 - i, 0), (ph.width - 1 - i, ph.height)], fill=int(255 * i / 220))
bg.paste(ph, (360 - int(cx), H - ph.height), m)
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), txt, font=f); x = x - (b[2] - b[0]) if x < 0 else x
    x = W - 40 - (b[2] - b[0]) if x == "R" else x
    d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
def rline(txt, y, size, col):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), txt, font=f); x = W - 44 - (b[2] - b[0])
    d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
rline("THE MOST", 120, 100, WH)
bb = rline("OVERRATED", 236, 150, RED)
rline("EVER?", 452, 112, WH)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0]), bb[3] + 28 - 30 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(15 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_lj.jpg", quality=94); print("ok")
