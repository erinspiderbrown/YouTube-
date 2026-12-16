"""Henner thumbnail, Roberts style: one real sharp photo (ASU staff headshot) on its own white studio backdrop, left half;
3 lines heavy italic on the right, one giant red word + red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/patrick-henner/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_asu_headshot.jpg").convert("RGB")
s = 1000 / src.height; ph = src.resize((int(src.width * s), 1000), Image.LANCZOS)   # 800x1000
ph = ph.crop((0, 40, ph.width, 40 + 760))                                              # head near the top, shoulders to the bottom
ph = ImageEnhance.Contrast(ph).enhance(1.12); ph = ImageEnhance.Sharpness(ph).enhance(1.15)
# backdrop colour from the photo's own studio wall (right edge), extended across the frame with a soft blend
a = np.asarray(ph).astype(float); wall = np.median(a[60:700, -40:].reshape(-1, 3), axis=0)
bg = Image.new("RGB", (W, H), tuple(int(x) for x in wall))
g = np.linspace(1.0, 0.86, W)[None, :, None] * np.linspace(1.0, 0.92, H)[:, None, None]   # gentle studio falloff
bg = Image.fromarray(np.clip(np.asarray(bg).astype(float) * g, 0, 255).astype(np.uint8))
x0 = -40; m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(120): md.line([(ph.width - 1 - i, 0), (ph.width - 1 - i, ph.height)], fill=int(255 * i / 120))   # feather the right edge into the wall
bg.paste(ph, (x0, H - ph.height), m)
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x=690):
    f = ImageFont.truetype(F, size); d.text((x + 4, y + 5), txt, font=f, fill=(0, 0, 0, 90)); d.text((x, y), txt, font=f, fill=col)
    return d.textbbox((x, y), txt, font=f)
INK = (18, 18, 20); RED = (206, 18, 32)
line("GEORGIA", 120, 92, INK); line("KEPT IT", 228, 92, INK)
bb = line("QUIET", 338, 164, RED, x=676)
# red swoosh under the red word
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0] + 20), bb[3] + 26 - 34 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(16 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_ph.jpg", quality=94); print("ok")
