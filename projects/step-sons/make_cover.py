"""Covers for the "Step Sons" (Noah Lyles diss) music video.
TikTok vertical 1080x1920 + 16:9 1920x1080, built from the video's own frames."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
SRC = sys.argv[1]      # folder with h_100.0.png (Noah + user split) and h_75.0.png (studio)
OUT = sys.argv[2]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/fonts/Montserrat-BlackItalic.ttf")
RED = (232, 28, 36)

def grade(im, con=1.12, col=1.12, bri=1.02):
    im = ImageEnhance.Contrast(im).enhance(con); im = ImageEnhance.Color(im).enhance(col)
    im = ImageEnhance.Brightness(im).enhance(bri)
    return im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))

def fit(im, box, w, h):
    return im.crop(box).resize((w, h), Image.LANCZOS)

def vignette(im, s=0.55):
    w, h = im.size; m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    d.ellipse((-w * .25, -h * .2, w * 1.25, h * 1.2), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(w // 5))
    return Image.composite(im, ImageEnhance.Brightness(im).enhance(s), m)

def shadow_text(base, xy, txt, font, fill, off=10, blur=12, anchor="la"):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + off, xy[1] + off), txt, font=font, fill=(0, 0, 0, 230), anchor=anchor)
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(base).text(xy, txt, font=font, fill=fill, anchor=anchor)

def swoosh(base, x0, x1, y, th=22):
    s = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    pts = [(x0 + (x1 - x0) * t / 40, y - 18 * (t / 40) ** 1.6) for t in range(41)]
    for i, p in enumerate(pts):
        r = th * (0.35 + 0.65 * min(1, i / 12)) * (1 - 0.6 * max(0, (i - 30) / 10))
        d.ellipse((p[0] - r, p[1] - r * .55, p[0] + r, p[1] + r * .55), fill=RED + (255,))
    base.alpha_composite(s)

def title(base, cx, y, maxw, small):
    fs = ImageFont.truetype(F, small)
    shadow_text(base, (cx, y), "NOAH LYLES DISS", fs, (255, 255, 255), off=5, blur=6, anchor="mt")
    size = 300
    while True:
        fb = ImageFont.truetype(F, size); gap = size * .18
        w1 = fb.getlength("STEP"); w2 = fb.getlength("SONS")
        if w1 + gap + w2 <= maxw: break
        size -= 4
    x = cx - (w1 + gap + w2) / 2; ty = y + small + 18
    shadow_text(base, (x, ty), "STEP", fb, (255, 255, 255))
    shadow_text(base, (x + w1 + gap, ty), "SONS", fb, RED)
    asc, desc = fb.getmetrics()
    swoosh(base, int(x + w1 + gap + 10), int(x + w1 + gap + w2), int(ty + asc + desc * .3), th=int(size * .1))

split = Image.open(f"{SRC}/h_100.0.png").convert("RGB")
studio = Image.open(f"{SRC}/h_75.0.png").convert("RGB")

# ---------- vertical 1080x1920 ----------
V = Image.new("RGBA", (1080, 1920), (8, 8, 14, 255))
noah = grade(fit(split, (0, 120, 1040, 1020), 1080, 935))
V.paste(vignette(noah, .6), (0, 0))
me = grade(fit(studio, (640, 0, 1920, 1043), 1080, 880))
V.paste(vignette(me, .6), (0, 1040))
# title band
band = Image.new("RGBA", (1080, 420), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
for y in range(420):
    a = int(235 * min(1, min(y, 420 - y) / 90)); bd.line((0, y, 1080, y), fill=(6, 6, 10, a))
V.alpha_composite(band, (0, 760))
title(V, 540, 805, 1000, 54)
V.convert("RGB").save(f"{OUT}/stepsons_cover_vertical.jpg", quality=95)

# ---------- 16:9 1920x1080 ----------
Hz = Image.new("RGBA", (1920, 1080), (8, 8, 14, 255))
Hz.paste(vignette(grade(split), .55), (0, 0))
dark = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); dd = ImageDraw.Draw(dark)
for y in range(1080):
    a = int(235 * max(0, (y - 600) / 480) ** 1.2); dd.line((0, y, 1920, y), fill=(4, 4, 8, a))
Hz.alpha_composite(dark)
title(Hz, 960, 720, 1300, 62)
Hz.convert("RGB").save(f"{OUT}/stepsons_cover_16x9.jpg", quality=95)
