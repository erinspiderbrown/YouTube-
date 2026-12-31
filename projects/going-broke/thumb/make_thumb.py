"""Going Broke thumbnail, Roberts style: one real sharp photo (Fred Kerley, 2018 USA Indoor Championships, Wikimedia Commons; author and licence in the video description
) on the left, its busy crowd darkened into a clean dark panel; 3 lines heavy italic on the right, one giant red word + red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/going-broke/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_kerley_2018_usa_indoor.jpg").convert("RGB")
ph = src.crop((520, 0, 2760, 2560))                 # waist-up, head near the top
s = 760 / ph.height; ph = ph.resize((int(ph.width * s), 760), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.10); ph = ImageEnhance.Sharpness(ph).enhance(1.1)
a = np.asarray(ph).astype(float)
# darken the crowd: radial falloff from the athlete's torso, so the background reads dark and quiet
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
cx, cy = a.shape[1] * 0.50, a.shape[0] * 0.42
r = np.sqrt(((xx - cx) / (a.shape[1] * 0.42)) ** 2 + ((yy - cy) / (a.shape[0] * 0.75)) ** 2)
k = np.clip(1.15 - 0.75 * r, 0.28, 1.0)[..., None]
a = a * k; a[..., :] = a * np.array([0.96, 0.97, 1.02])
ph = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), (0, 0, 0))
g = np.linspace(0.0, 1.0, W)[None, :, None]
base = np.array([10, 12, 18])[None, None, :] * (1 - 0.4 * g) * np.ones((H, 1, 1))
bg = Image.fromarray(base.astype(np.uint8))
x0 = -30; m = Image.new("L", ph.size, 255); md = ImageDraw.Draw(m)
for i in range(160): md.line([(ph.width - 1 - i, 0), (ph.width - 1 - i, ph.height)], fill=int(255 * i / 160))
bg.paste(ph, (x0, H - ph.height), m)
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x=640):
    f = ImageFont.truetype(F, size); d.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0)); d.text((x, y), txt, font=f, fill=col)
    return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
line("TRACK STARS", 130, 78, WH, x=620); line("ARE GOING", 224, 78, WH, x=620)
bb = line("BROKE", 318, 168, RED, x=608)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0] + 20), bb[3] + 30 - 34 * (t - 0.15) * (1 - t) - 10 * t) for t in np.linspace(0, 1, 60)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(16 * (1 - abs(i / 59 - 0.45)))))
bg = Image.alpha_composite(bg.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_gb.jpg", quality=94); print("ok")
