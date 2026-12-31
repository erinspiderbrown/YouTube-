"""Bolt thumbnail: one sharp real frame of Bolt looking down (TVJ, Jan 27 2023), a torn bank-statement slip on the left
($12,700,000 struck through, $12,000 in red), big cream condensed question. python3 make_thumb.py FRAME.jpg OUT.jpg [TEXT]"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 1280, 720
F = "/home/user/YouTube-/tools/fonts/"
frame, out = sys.argv[1:3]
TEXT = sys.argv[3] if len(sys.argv) > 3 else "WHO ROBBED BOLT?"
GREEN, PAPER, RED, INK, CREAM = (13, 36, 29), (239, 232, 214), (194, 54, 43), (20, 22, 20), (246, 236, 210)
def font(n, s, w=None):
    f = ImageFont.truetype(F + n, s)
    if w:
        try: f.set_variation_by_axes([w, 106])
        except Exception: pass
    return f

src = Image.open(frame).convert("RGB")   # 1920x1080, TVJ lower third starts ~y 790
face = src.crop((430, 40, 1330, 790))     # Bolt head + shoulders, above the lower third
face = face.resize((int(face.width * 720 / face.height), 720), Image.LANCZOS)
face = ImageEnhance.Contrast(ImageEnhance.Color(face).enhance(0.92)).enhance(1.12)
face = face.filter(ImageFilter.UnsharpMask(2, 110, 2))
a = np.asarray(face).astype(np.float32); a[..., 0] *= 1.02; a[..., 2] *= 0.95
face = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
bg = Image.new("RGB", (W, H), GREEN)
fx = W - face.width + 60
m = np.clip((np.arange(face.width) - 20) / 260, 0, 1)[None, :].repeat(face.height, 0)
bg.paste(face, (fx, 0), Image.fromarray((m * 255).astype(np.uint8)))
# vignette
vg = Image.new("L", (W, H), 0); d = ImageDraw.Draw(vg); d.rectangle((0, 0, W, H), fill=0)
v = np.zeros((H, W), np.float32); yy, xx = np.mgrid[0:H, 0:W]; v = np.clip(((xx - W * 0.62) / W) ** 2 + ((yy - H * 0.4) / H) ** 2, 0, 1)
bg = Image.fromarray(np.clip(np.asarray(bg).astype(np.float32) * (1 - 0.55 * v[..., None]), 0, 255).astype(np.uint8))
# statement slip
sw, sh = 470, 300
slip = Image.new("RGBA", (sw, sh), PAPER + (255,)); c = ImageDraw.Draw(slip)
for k in range(18):
    pts = [(i, sh * (k + .5) / 18 + 6 * math.sin(i / 23 + k)) for i in range(0, sw + 6, 6)]
    c.line(pts, fill=(40, 90, 70, 34), width=1)
c.text((26, 20), "ACCOUNT BALANCE", font=font("MartianMono[wdth,wght].ttf", 20, 640), fill=GREEN)
c.line((26, 54, sw - 26, 54), fill=GREEN, width=2)
f1 = font("MartianMono[wdth,wght].ttf", 46, 600)
c.text((26, 76), "$12,700,000", font=f1, fill=INK)
tw = c.textlength("$12,700,000", font=f1); c.line((18, 108, 34 + tw, 100), fill=RED, width=7)
f2 = font("MartianMono[wdth,wght].ttf", 84, 760)
c.text((22, 160), "$12,000", font=f2, fill=RED)
slip = slip.rotate(4, resample=Image.BICUBIC, expand=True)
shd = Image.new("RGBA", slip.size, (0, 0, 0, 0)); shd.putalpha(slip.split()[3].point(lambda v: int(v * 0.6))); shd = shd.filter(ImageFilter.GaussianBlur(14))
bg = bg.convert("RGBA"); bg.alpha_composite(shd, (52, 72)); bg.alpha_composite(slip, (40, 58))
# question
d = ImageDraw.Draw(bg); fq = font("BebasNeue-Regular.ttf", 150)
words = TEXT.split(); line1 = " ".join(words[:-1]); line2 = words[-1]
y = 430
for ln, col in ((line1, CREAM), (line2, CREAM)):
    for o in range(10, 0, -2): d.text((44 + o * 0.4, y + o * 0.6), ln, font=fq, fill=(0, 0, 0, 30))
    d.text((44, y), ln, font=fq, fill=col); y += 132
bg.convert("RGB").save(out, quality=93)
print("ok", out)
