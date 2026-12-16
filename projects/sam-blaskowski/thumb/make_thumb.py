"""Sam Blaskowski thumbnail, Roberts style (user, 15 Dec 2026): one real sharp competition photo (Sam screaming after a race,
from the user's own Wisconsin video, cropped above the burned caption), right side darkened, 3 lines heavy italic white with one
giant red word, red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
P = "/home/user/YouTube-/projects/sam-blaskowski/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1920, 1080
src = Image.open(f"{P}/w24_top.png").convert("RGB")          # 1080x420, face centre ~x 540, y 200
s = H / 420 * 1.0; im = src.resize((round(src.width * s), H), Image.LANCZOS)   # 2777x1080
im = im.filter(ImageFilter.UnsharpMask(radius=3, percent=90, threshold=2))
fx = 540 * s; x0 = int(fx - 520)
canvas = Image.new("RGB", (W, H)); canvas.paste(im.crop((x0, 0, x0 + W, H)), (0, 0)); im = canvas
im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.06)
a = np.asarray(im).astype(np.float32)
x = np.linspace(0, 1, W)[None, :, None]
dark = np.clip((x - 0.47) / 0.12, 0, 1) * 0.88
a = a * (1 - dark) + 8 * dark
yy = np.linspace(-1, 1, H)[:, None, None]; xx = np.linspace(-1, 1, W)[None, :, None]
a *= (1 - 0.30 * np.clip(xx ** 2 + yy ** 2 - 0.5, 0, 1))
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def line(txt, size, y, fill, x0=1040):
    f = ImageFont.truetype(F, size)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x0 + 6, y + 8), txt, font=f, fill=(0, 0, 0, 170))
    b = sh.filter(ImageFilter.GaussianBlur(10)); im.paste(b, (0, 0), b)
    ImageDraw.Draw(im).text((x0, y), txt, font=f, fill=fill)
line("THE FASTEST", 118, 110, (255, 255, 255))
line("WHITE MAN", 132, 270, (255, 255, 255))
fs = 240
while ImageFont.truetype(F, fs).getbbox("EXPOSED")[2] > 840: fs -= 5
line("EXPOSED", fs, 470, (235, 20, 20), 1020)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sw)
pts = [(1050 + i * 7.4, 800 + 10 * np.sin(i / 105 * 3.1) - i * 0.18) for i in range(106)]
for i, (px, py) in enumerate(pts):
    r = 4 + 9 * np.sin(i / 105 * 3.14); ds.ellipse((px - r, py - r * 0.75, px + r, py + r * 0.75), fill=(235, 20, 20, 255))
im.paste(sw, (0, 0), sw)
im.save(f"{P}/thumb_sb.jpg", quality=93); print("ok")
