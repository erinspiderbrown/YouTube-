"""Jamaica thumbnail v2 (user: not built around Bolt). Yohan Blake 'Beast' claw, London 2012 (Nick Webb / Ludovic Peron Commons photo),
Roberts style: real photo left, right side darkened, 3 lines heavy italic white with one giant red word, red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
P = "/home/user/YouTube-/projects/jamaica-failed-tests"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1920, 1080
im = Image.open(f"{P}/photos_raw/blake3.jpg").convert("RGB")   # 1920x1803
s = 1.0; im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
# Blake's face sits ~x 0.42, y 0.25 of the photo; put it around x 470
fx, fy = 0.42*im.width, 0.30*im.height
x0 = int(fx - 470); y0 = int(fy - 420)
x0 = max(0, min(x0, im.width - W)); y0 = max(0, min(y0, im.height - H))
im = im.crop((x0, y0, x0 + W, y0 + H))
im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.04)
a = np.asarray(im).astype(np.float32)
x = np.linspace(0, 1, W)[None, :, None]
dark = np.clip((x - 0.50) / 0.10, 0, 1) * 0.86
a = a * (1 - dark) + 8 * dark
yy = np.linspace(-1, 1, H)[:, None, None]; xx = np.linspace(-1, 1, W)[None, :, None]
a *= (1 - 0.28 * np.clip(xx ** 2 + yy ** 2 - 0.5, 0, 1))
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def line(txt, size, y, fill, x0=1050):
    f = ImageFont.truetype(F, size)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x0 + 6, y + 8), txt, font=f, fill=(0, 0, 0, 170))
    b = sh.filter(ImageFilter.GaussianBlur(10)); im.paste(b, (0, 0), b)
    ImageDraw.Draw(im).text((x0, y), txt, font=f, fill=fill); return f.getbbox(txt)
line("THEY ALL", 140, 120, (255, 255, 255))
fs = 270
while ImageFont.truetype(F, fs).getbbox("FAILED")[2] > 830: fs -= 5
line("FAILED", fs, 300, (235, 20, 20), 1030)
line("DRUG TESTS", 118, 610, (255, 255, 255))
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sw)
pts = [(1060 + i * 7.4, 810 + 10 * np.sin(i / 105 * 3.1) - i * 0.18) for i in range(106)]
for i, (px, py) in enumerate(pts):
    r = 4 + 9 * np.sin(i / 105 * 3.14); ds.ellipse((px - r, py - r * 0.75, px + r, py + r * 0.75), fill=(235, 20, 20, 255))
im.paste(sw, (0, 0), sw)
im.save(f"{P}/thumb/thumb_jm_v2.jpg", quality=93)
