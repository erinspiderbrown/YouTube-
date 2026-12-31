"""Obadele Thompson thumbnail, Roberts style: one real competition photo (Obadele Thompson with the Barbados flag after the
Sydney 2000 100m final, Wikimedia Commons, Jimmy Harris, CC BY 2.0) on the left fading into a dark panel; 3 lines heavy
italic on the right, one giant red number + red swoosh: HE RAN / 9.69 / FIRST."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/obadele-thompson/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_oba.jpg").convert("RGB")      # 703x1114, face ~ (460, 230)
ph = src.crop((0, 0, 703, 900)); s = 780 / ph.height
ph = ph.resize((int(ph.width * s), 780), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Color(ph).enhance(1.08); ph = ph.filter(ImageFilter.UnsharpMask(3, 120, 2))
a = np.asarray(ph).astype(float); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
cx, cy = 460 * s, 230 * s + 60
r = np.sqrt(((xx - cx) / (a.shape[1] * 0.60)) ** 2 + ((yy - cy) / (a.shape[0] * 0.85)) ** 2)
a = a * np.clip(1.30 - 0.85 * r, 0.12, 1.0)[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), (10, 10, 14))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(220): md.line([(ph.width - 1 - i, 0), (ph.width - 1 - i, ph.height)], fill=int(255 * i / 220))
bg.paste(ph, (330 - int(cx), H - ph.height + 40), m)
d = ImageDraw.Draw(bg)
def rline(txt, y, size, col):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), txt, font=f); x = W - 44 - (b[2] - b[0])
    d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
rline("HE RAN", 96, 118, WH)
bb = rline("9.69", 232, 200, RED)
rline("FIRST", 488, 128, WH)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0]), bb[3] + 26 - 30 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(22 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_otl.jpg", quality=94); print("ok")
