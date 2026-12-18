"""Athlos thumbnail, Roberts style: one real sharp frame (Alexis Ohanian at Athlos NYC, Scripps Sports broadcast) on the right, crowd darkened
into a clean dark panel; 3 lines heavy italic on the left, one giant red word + red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/athlos/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
ph = Image.open(f"{D}/src_ohanian_nyc.png").convert("RGB").crop((520, 0, 1480, 1080))
s = 760 / ph.height; ph = ph.resize((int(ph.width * s), 760), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Sharpness(ph).enhance(1.25)
a = np.asarray(ph).astype(float)
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
cx, cy = a.shape[1] * 0.42, a.shape[0] * 0.40
r = np.sqrt(((xx - cx) / (a.shape[1] * 0.40)) ** 2 + ((yy - cy) / (a.shape[0] * 0.70)) ** 2)
a = a * np.clip(1.2 - 0.85 * r, 0.22, 1.0)[..., None]
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
g = np.linspace(1.0, 0.0, W)[None, :, None]
bg = Image.fromarray((np.array([10, 12, 18])[None, None, :] * (1 - 0.4 * g) * np.ones((H, 1, 1))).astype(np.uint8))
m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(170): md.line([(i, 0), (i, ph.height)], fill=int(255 * i / 170))
x0 = W - ph.width + 40; bg.paste(ph, (x0, H - ph.height + 10), m)
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x):
    f = ImageFont.truetype(F, size); d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col)
    return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
line("HE'S JUST", 120, 84, WH, 52)
bb = line("USING", 214, 178, RED, 40)
line("WOMEN'S TRACK", 440, 76, WH, 52)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0] + 10), bb[3] + 26 - 34 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(16 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_ath.jpg", quality=94); print("ok")
