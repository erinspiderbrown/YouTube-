"""Olympians thumbnail, Roberts style: one real sharp Paris 2024 photo (Sharon Firisua, 100m heat; agency still from the WION package,
cropped above the banner) on the right, crowd darkened into a dark panel; 3 lines heavy italic on the left, one giant red word + red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/olympians-not-elite/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
ph = Image.open(f"{D}/src_firisua_paris.png").convert("RGB").crop((600, 0, 1920, 830))
s = 770 / ph.height; ph = ph.resize((int(ph.width * s), 770), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Sharpness(ph).enhance(1.6); ph = ImageEnhance.Color(ph).enhance(1.05)
a = np.asarray(ph).astype(float)
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
cx, cy = (1100 - 600) * s, a.shape[0] * 0.38
r = np.sqrt(((xx - cx) / (a.shape[1] * 0.34)) ** 2 + ((yy - cy) / (a.shape[0] * 0.72)) ** 2)
a = a * np.clip(1.25 - 0.95 * r, 0.16, 1.0)[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), (10, 11, 16))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(220): md.line([(i, 0), (i, ph.height)], fill=int(255 * i / 220))
x0 = 900 - int(cx); bg.paste(ph, (x0, H - ph.height + 30), m)
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x):
    f = ImageFont.truetype(F, size); d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col)
    return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
line("MOST", 96, 96, WH, 48)
line("OLYMPIANS", 200, 96, WH, 40)
bb = line("SUCK", 318, 210, RED, 30)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0] + 10), bb[3] + 26 - 34 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(16 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_one.jpg", quality=94); print("ok")
