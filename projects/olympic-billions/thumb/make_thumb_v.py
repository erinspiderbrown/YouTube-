"""Olympic billions thumbnail, Roberts style: one real sharp Paris 2024 photo (Noah Lyles before a 100m heat, 3 Aug 2024,
Wikimedia Commons, CC BY 4.0) on the right, the track darkened into a dark panel; 3 lines heavy italic on the left,
one giant red word + red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/olympic-billions/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_lyles_paris.jpg").convert("RGB")
ph = src.crop((420, 420, 3240, 3600))                       # Lyles, hand up, face top third
s = 790 / ph.height; ph = ph.resize((int(ph.width * s), 790), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.14); ph = ImageEnhance.Sharpness(ph).enhance(1.4); ph = ImageEnhance.Color(ph).enhance(1.02)
a = np.asarray(ph).astype(float)
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
cx, cy = (1792 - 420) * s, (1500 - 420) * s
r = np.sqrt(((xx - cx) / (a.shape[1] * 0.36)) ** 2 + ((yy - cy) / (a.shape[0] * 0.80)) ** 2)
a = a * np.clip(1.30 - 0.95 * r, 0.14, 1.0)[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), (10, 11, 16))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(240): md.line([(i, 0), (i, ph.height)], fill=int(255 * i / 240))
x0 = 960 - int(cx); bg.paste(ph, (x0, H - ph.height + 40), m)
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x):
    f = ImageFont.truetype(F, size); d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col)
    return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
import os
L=os.environ.get("TL","THEY MADE|$12B|ATHLETES: $0").split("|"); S=[int(x) for x in os.environ.get("TS","92,236,80").split(",")]
line(L[0], 84, S[0], WH, 48)
bb = line(L[1], 186, S[1], RED, 34)
line(L[2], 186+int(S[1]*1.2)+10, S[2], WH, 40)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0] + 10), bb[3] + 30 - 34 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(16 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_ob.jpg", quality=94); print("ok")
