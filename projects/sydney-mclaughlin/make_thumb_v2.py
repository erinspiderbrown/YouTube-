"""Sydney thumbnail v2: before/after split. Left = smiling at her 2019 New Balance shoot (warm), right = crying in her car,
June 2021 (cold), torn-paper seam between them, big cream question across the bottom.
python3 make_thumb_v2.py HAPPY.png CRY_FRAME.png OUT.jpg [TEXT]"""
import sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 1280, 720
F = "/home/user/YouTube-/tools/fonts/"
happy, cry, out = sys.argv[1:4]
TEXT = sys.argv[4] if len(sys.argv) > 4 else "WHAT CHANGED?"
random.seed(7)

def panel(path, box, size):
    im = Image.open(path).convert("RGB").crop(box)
    return im.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))

def grade(im, sat, bright, contrast, tint):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    a = np.asarray(im).astype(np.float32) * np.array(tint, np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

PW = 700  # each panel a bit wider than half; the seam overlaps them
L = panel(happy, (300, 0, 1000, 720), (PW, H))
L = grade(L, 1.25, 1.2, 1.12, (1.06, 1.0, 0.92))
R = panel(cry, (0, 360, 576, 1008), (PW, int(PW * 648 / 576)))
R = R.crop((0, 40, PW, 40 + H))
R = grade(R, 0.35, 0.82, 1.25, (0.88, 0.95, 1.08))

im = Image.new("RGB", (W, H))
im.paste(L, (-40, 0))
# torn seam: jagged line around x=640
pts = []; x = 640
for y in range(-10, H + 20, 18):
    x = 640 + random.randint(-16, 16); pts.append((x, y))
mask = Image.new("L", (W, H), 0); d = ImageDraw.Draw(mask)
d.polygon(pts + [(W + 10, H + 20), (W + 10, -10)], fill=255)
Rfull = Image.new("RGB", (W, H)); Rfull.paste(R, (W - PW + 40, 0))
# white paper edge + shadow under the right half
edge = mask.filter(ImageFilter.MaxFilter(9))
shadow = mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(10))
im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, shadow.point(lambda v: int(v * 0.7)))
im = Image.composite(Image.new("RGB", (W, H), (236, 230, 218)), im, edge)
im = Image.composite(Rfull, im, mask)

# vignette
yy, xx = np.mgrid[0:H, 0:W]
v = 1 - 0.45 * np.clip(((xx - W / 2) / (W / 1.6)) ** 2 + ((yy - H / 2) / (H / 1.3)) ** 2, 0, 1)
im = Image.fromarray((np.asarray(im).astype(np.float32) * v[..., None]).astype(np.uint8)).convert("RGBA")

# bottom gradient for text
g = Image.new("L", (1, H)); g.putdata([int(max(0, (y - H * 0.55) / (H * 0.45)) ** 1.4 * 210) for y in range(H)])
im.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [g.resize((W, H))]))

def text_layer(txt, font, fill, size):
    f = ImageFont.truetype(font, size); b = f.getbbox(txt)
    t = Image.new("RGBA", (b[2] - b[0] + 40, b[3] - b[1] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((20 - b[0], 20 - b[1]), txt, font=f, fill=fill)
    return t

big = text_layer(TEXT, F + "BebasNeue-Regular.ttf", (245, 236, 214, 255), 210)
if big.width > W - 80:
    big = big.resize((W - 80, int(big.height * (W - 80) / big.width)), Image.LANCZOS)
bx, by = (W - big.width) // 2, H - big.height - 6
sh = Image.new("RGBA", big.size, (0, 0, 0, 0)); sh.putalpha(big.split()[-1].filter(ImageFilter.GaussianBlur(10)).point(lambda a: int(a * 0.85)))
im.alpha_composite(sh, (bx + 4, by + 8)); im.alpha_composite(big, (bx, by))

im = im.convert("RGB")
# light grain
n = np.random.default_rng(1).normal(0, 4, (H, W, 1))
im = Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + n, 0, 255).astype(np.uint8))
im.save(out, quality=94)
print("wrote", out)
