"""Trackflation thumbnail, Roberts style: one real, sharp photo (syringe close-up, VICE Sports steroid doc frame) on the left
fading into a dark panel; 3 lines heavy italic on the right, one giant red word + red swoosh: HIGH SCHOOLERS / ON / DRUGS."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/trackflation/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_syringe.jpg").convert("RGB")   # 1920x1080, needle tip ~ (1380, 300)
ph = src.crop((520, 120, 1620, 1080)).resize((825, 720), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.18); ph = ImageEnhance.Color(ph).enhance(1.05); ph = ph.filter(ImageFilter.UnsharpMask(3, 110, 2))
a = np.asarray(ph).astype(float) * np.array([0.92, 0.95, 1.0]); yy, xx = np.mgrid[0:720, 0:825]
r = np.sqrt(((xx - 430) / 620) ** 2 + ((yy - 300) / 560) ** 2)
a = a * np.clip(1.25 - 0.9 * r, 0.10, 1.0)[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), (10, 10, 14))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(260): md.line([(ph.width - 1 - i, 0), (ph.width - 1 - i, ph.height)], fill=int(255 * i / 260))
bg.paste(ph, (-40, 0), m)
d = ImageDraw.Draw(bg)
def rline(txt, y, size, col):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), txt, font=f); x = W - 44 - (b[2] - b[0])
    d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
rline("HIGH SCHOOL", 70, 92, WH)
rline("KIDS ON", 186, 104, WH)
bb = rline("DRUGS", 318, 200, RED)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0]), bb[3] + 30 - 30 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(22 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_tf.jpg", quality=94); print("ok")
