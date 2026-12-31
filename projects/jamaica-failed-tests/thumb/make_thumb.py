"""Jamaica thumbnail in the user's Roberts style: one real sharp photo (Bolt, photo by Neil, CC BY 2.0), athlete left,
3 lines heavy italic white on the right, one giant red word, thin red swoosh. No cutouts."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
P = "/home/user/YouTube-/projects/jamaica-failed-tests"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1920, 1080
im = Image.open(f"{P}/photos_raw/bolt3.jpg").convert("RGB")
s = W / im.width; im = im.resize((W, round(im.height * s)), Image.LANCZOS)
top = 0; im = im.crop((0, top, W, top + H))
im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.05)
a = np.asarray(im).astype(np.float32)
x = np.linspace(0, 1, W)[None, :, None]
dark = np.clip((x - 0.36) / 0.22, 0, 1) * 0.86   # right side to near-black, keeps the photo's own soft background
a = a * (1 - dark) + 8 * dark
yy = np.linspace(-1, 1, H)[:, None, None]; xx = np.linspace(-1, 1, W)[None, :, None]
a *= (1 - 0.28 * np.clip(xx ** 2 + yy ** 2 - 0.5, 0, 1))
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(im)
def line(txt, size, y, fill, x0=1010):
    f = ImageFont.truetype(F, size)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x0 + 6, y + 8), txt, font=f, fill=(0, 0, 0, 170))
    im.paste(sh.filter(ImageFilter.GaussianBlur(10)), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).text((x0, y), txt, font=f, fill=fill); return f.getbbox(txt)
line("THEY ALL", 140, 70, (255, 255, 255))
line("FAILED BUT", 140, 240, (255, 255, 255))
bb = line("HIM?", 330, 400, (235, 20, 20), 1000)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sw)
pts = [(1030 + i * 6.4, 800 + 10 * np.sin(i / 105 * 3.1) - i * 0.18) for i in range(106)]
for i, (px, py) in enumerate(pts):
    r = 4 + 9 * np.sin(i / 105 * 3.14) ; ds.ellipse((px - r, py - r * 0.75, px + r, py + r * 0.75), fill=(235, 20, 20, 255))
im.paste(sw, (0, 0), sw)
im.save(f"{P}/thumb/thumb_jm.jpg", quality=93); im.resize((640, 360), Image.LANCZOS).save("/tmp/claude-0/s/851109951036/scratchpad/thumb_small.jpg")
