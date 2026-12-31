"""Fred Kerley thumbnail, Roberts style: one real sharp competition photo (Fred Kerley, 2018 USA Indoor Championships,
Wikimedia Commons 'Fred Kerley (USA) 2018.jpg', CC BY 2.0) on the left, background darkened into a dark panel;
3 lines heavy italic on the right, one giant red word + red swoosh: THE BAN / HELPED / HIM."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/fred-kerley/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_kerley.jpg").convert("RGB")      # 1280x1616, face ~ (640, 420)
fx, fy = 640, 430
ph = src.crop((0, 120, 1280, 1300))
s = 780 / ph.height; ph = ph.resize((int(ph.width * s), 780), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Sharpness(ph).enhance(1.25)
a = np.asarray(ph).astype(float); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
cx, cy = fx * s, (fy - 120) * s + 60
r = np.sqrt(((xx - cx) / (a.shape[1] * 0.46)) ** 2 + ((yy - cy) / (a.shape[0] * 0.80)) ** 2)
a = a * np.clip(1.30 - 0.90 * r, 0.10, 1.0)[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), (10, 10, 14))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(200): md.line([(ph.width - 1 - i, 0), (ph.width - 1 - i, ph.height)], fill=int(255 * i / 200))
bg.paste(ph, (330 - int(cx), H - ph.height), m)
d = ImageDraw.Draw(bg)
def rline(txt, y, size, col):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), txt, font=f); x = W - 44 - (b[2] - b[0])
    d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
rline("THE BAN", 110, 112, WH)
bb = rline("HELPED", 238, 170, RED)
rline("HIM", 476, 124, WH)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0]), bb[3] + 26 - 30 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(15 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_kf.jpg", quality=94); print("ok")
