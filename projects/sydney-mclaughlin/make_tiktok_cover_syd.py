"""Vertical 1080x1920 TikTok cover matching thumbnail_v2: smiling (warm) on top, crying in her car (cold) below,
torn-paper seam between them, "WHAT CHANGED?" in cream Bebas across the seam.
python3 make_tiktok_cover_syd.py HAPPY.png CRY_FRAME.png OUT.jpg"""
import sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 1080, 1920
F = "/home/user/YouTube-/tools/fonts/"
happy, cry, out = sys.argv[1:4]
random.seed(7)

def grade(im, sat, bright, contrast, tint):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    a = np.asarray(im).astype(np.float32) * np.array(tint, np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

PH = 1020  # each panel slightly taller than half; the seam overlaps them
# top: 1280x720 photo-shoot frame, face centred around x=650
T = Image.open(happy).convert("RGB").crop((650 - 380, 0, 650 + 380, 718)).resize((W, PH), Image.LANCZOS)
T = grade(T.filter(ImageFilter.UnsharpMask(2, 90, 2)), 1.25, 1.2, 1.12, (1.06, 1.0, 0.92))
# bottom: 576x1280 car frame, face around y=380..760
B = Image.open(cry).convert("RGB").crop((0, 250, 576, 250 + 544)).resize((W, PH), Image.LANCZOS)
B = grade(B.filter(ImageFilter.UnsharpMask(2, 90, 2)), 0.35, 0.82, 1.25, (0.88, 0.95, 1.08))

im = Image.new("RGB", (W, H)); im.paste(T, (0, 0))
pts = [(x, 960 + random.randint(-18, 18)) for x in range(-10, W + 30, 20)]
mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(pts + [(W + 30, H + 10), (-10, H + 10)], fill=255)
Bfull = Image.new("RGB", (W, H)); Bfull.paste(B, (0, H - PH))
edge = mask.filter(ImageFilter.MaxFilter(9))
shadow = mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(12))
im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, shadow.point(lambda v: int(v * 0.7)))
im = Image.composite(Image.new("RGB", (W, H), (236, 230, 218)), im, edge)
im = Image.composite(Bfull, im, mask)

yy, xx = np.mgrid[0:H, 0:W]
v = 1 - 0.4 * np.clip(((xx - W / 2) / (W / 1.3)) ** 2 + ((yy - H / 2) / (H / 1.5)) ** 2, 0, 1)
im = Image.fromarray((np.asarray(im).astype(np.float32) * v[..., None]).astype(np.uint8)).convert("RGBA")

# dark band behind the title, centred on the seam
band = Image.new("L", (1, H)); band.putdata([int(150 * max(0, 1 - abs(y - 960) / 230)) for y in range(H)])
im.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [band.resize((W, H))]))

def text_layer(txt, size):
    f = ImageFont.truetype(F + "BebasNeue-Regular.ttf", size); b = f.getbbox(txt)
    t = Image.new("RGBA", (b[2] - b[0] + 40, b[3] - b[1] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((20 - b[0], 20 - b[1]), txt, font=f, fill=(245, 236, 214, 255))
    return t

y = 960 - 205
for txt in ("WHAT", "CHANGED?"):
    t = text_layer(txt, 210)
    if t.width > W - 60: t = t.resize((W - 60, int(t.height * (W - 60) / t.width)), Image.LANCZOS)
    x = (W - t.width) // 2
    sh = Image.new("RGBA", t.size, (0, 0, 0, 0)); sh.putalpha(t.split()[-1].filter(ImageFilter.GaussianBlur(12)).point(lambda a: int(a * 0.9)))
    im.alpha_composite(sh, (x + 5, y + 10)); im.alpha_composite(t, (x, y)); y += t.height - 30

im = im.convert("RGB")
n = np.random.default_rng(1).normal(0, 4, (H, W, 1))
Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + n, 0, 255).astype(np.uint8)).save(out, quality=94)
print("wrote", out)
