"""Tara Davis-Woodhall thumbnail, Roberts style (user, 15 Dec 2026): one real photo (Tara in her USA kit drinking champagne,
Olympic night, from their own vlog), right side darkened, 3 lines heavy italic white with one giant red word, red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
P = "/home/user/YouTube-/projects/tara-davis/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1920, 1080
src = Image.open(sys.argv[1] if len(sys.argv) > 1 else f"{P}/src_champagne.png").convert("RGB")
s = H / src.height * 1.12; im = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
fx = 0.355 * im.width; x0 = int(fx - 520); y0 = int(0.02 * im.height)
canvas = Image.new("RGB", (W, H)); canvas.paste(im.crop((x0, y0, x0 + W, y0 + H)), (0, 0)); im = canvas
im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.05)
a = np.asarray(im).astype(np.float32)
x = np.linspace(0, 1, W)[None, :, None]
dark = np.clip((x - 0.50) / 0.12, 0, 1) * 0.90
a = a * (1 - dark) + 8 * dark
yy = np.linspace(-1, 1, H)[:, None, None]; xx = np.linspace(-1, 1, W)[None, :, None]
a *= (1 - 0.30 * np.clip(xx ** 2 + yy ** 2 - 0.5, 0, 1))
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def line(txt, size, y, fill, x0=1070):
    f = ImageFont.truetype(F, size)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x0 + 6, y + 8), txt, font=f, fill=(0, 0, 0, 170))
    b = sh.filter(ImageFilter.GaussianBlur(10)); im.paste(b, (0, 0), b)
    ImageDraw.Draw(im).text((x0, y), txt, font=f, fill=fill)
line("SHE THINKS", 124, 120, (255, 255, 255))
line("SHE'S", 132, 280, (255, 255, 255))
fs = 250
while ImageFont.truetype(F, fs).getbbox("BIGGER")[2] > 800: fs -= 5
line("BIGGER", fs, 470, (235, 20, 20), 1050)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sw)
pts = [(1080 + i * 7.0, 800 + 10 * np.sin(i / 105 * 3.1) - i * 0.18) for i in range(106)]
for i, (px, py) in enumerate(pts):
    r = 4 + 9 * np.sin(i / 105 * 3.14); ds.ellipse((px - r, py - r * 0.75, px + r, py + r * 0.75), fill=(235, 20, 20, 255))
im.paste(sw, (0, 0), sw)
im.save(f"{P}/thumb_td.jpg", quality=93); print("ok")
