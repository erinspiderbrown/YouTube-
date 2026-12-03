"""TikTok cover (1080x1920) from the YouTube thumbnail: same photo cropped tight on Sha'Carri's face, its own track
background extended above and below, the thumbnail's 'THIS IS REALLY BAD' + red swoosh redrawn crisply in the top third."""
from PIL import Image, ImageFilter, ImageDraw, ImageFont
import numpy as np
F = "/home/user/YouTube-/tools/fonts/Anton-Regular.ttf"
import cv2
T = Image.open("thumbnail_youtube.jpg").convert("RGB"); W, H = T.size
a = np.asarray(T).copy(); r = a[405:520, 820:1275].astype(int)       # remove the thumbnail's old title + swoosh
mk = np.zeros(a.shape[:2], np.uint8)
mk[405:520, 820:1275] = (((r.min(2) > 150) | ((r[..., 0] > 120) & (r[..., 0] > r[..., 1] * 1.7))) * 255).astype("uint8")
mk = cv2.dilate(mk, np.ones((15, 15), np.uint8))
T = Image.fromarray(cv2.inpaint(a, mk, 11, cv2.INPAINT_TELEA))
cx1, cx2 = 150, 880                                   # face + shoulder, left of the old title
body = T.crop((cx1, 0, cx2, H)); body = body.resize((1080, round(H * 1080 / (cx2 - cx1))), Image.LANCZOS)
body = body.filter(ImageFilter.UnsharpMask(2, 60, 2))
y0 = 500
bg = T.crop((900, 0, 1280, 300)).resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.GaussianBlur(45))
C = bg.copy()
bot = T.crop((cx1, int(H * 0.80), cx2, H)).resize((1080, 1920 - y0 - body.height + 260), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
C.paste(bot, (0, y0 + body.height - 260))
m = Image.new("L", body.size, 255); d = ImageDraw.Draw(m)
for i in range(260): d.line([(0, i), (body.width, i)], fill=int(255 * (i / 260) ** 1.3))
for i in range(240): d.line([(0, body.height - 1 - i), (body.width, body.height - 1 - i)], fill=int(255 * i / 240))
C.paste(body, (0, y0), m)
# darken top a touch so the title reads
g = Image.new("L", C.size, 0); dg = ImageDraw.Draw(g)
for y in range(700): dg.line([(0, y), (1080, y)], fill=int(120 * (1 - y / 700)))
C = Image.composite(Image.new("RGB", C.size, (0, 0, 0)), C, g)
# title: white heavy condensed italic, two lines, red swoosh under
S = 3; L = Image.new("RGBA", (1080 * S, 700 * S), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
f = ImageFont.truetype(F, 200 * S)
lines = ["THIS IS", "REALLY BAD"]; y = 40 * S
for t in lines:
    w = dl.textlength(t, font=f); dl.text(((1080 * S - w) / 2, y), t, font=f, fill=(255, 255, 255, 255)); y += 235 * S
# swoosh: tapered red stroke
pts = []
x0, x1, yb = 150 * S, 960 * S, 545 * S
for i in range(101):
    tt = i / 100; x = x0 + (x1 - x0) * tt; yy = yb - 22 * S * np.sin(np.pi * tt) * 0.6 - 18 * S * tt
    th = 30 * S * np.sin(np.pi * min(1, tt * 1.15)) ** 0.6 + 2 * S
    pts.append((x, yy, th))
poly = [(x, yy - th / 2) for x, yy, th in pts] + [(x, yy + th / 2) for x, yy, th in reversed(pts)]
dl.polygon(poly, fill=(226, 20, 20, 255))
L = L.transform(L.size, Image.AFFINE, (1, 0.12, -0.12 * 350 * S, 0, 1, 0), Image.BICUBIC)   # italic lean
L = L.resize((1080, 700), Image.LANCZOS)
sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.75)))
C = C.convert("RGBA"); C.alpha_composite(sh, (6, 150)); C.alpha_composite(L, (0, 140)); C = C.convert("RGB")
# vignette + light grain
g = Image.new("L", (1080, 1920), 0); dg = ImageDraw.Draw(g)
for r in range(0, 380, 4): dg.rectangle([r // 2, r, 1080 - r // 2, 1920 - r], outline=int(80 * (1 - r / 380)), width=4)
C = Image.composite(Image.new("RGB", C.size, (0, 0, 0)), C, g.filter(ImageFilter.GaussianBlur(30)))
n = np.random.default_rng(1).normal(0, 3.0, (1920, 1080, 1)).astype(int)
Image.fromarray(np.clip(np.asarray(C).astype(int) + n, 0, 255).astype("uint8")).save("tiktok_cover.jpg", quality=93)
print(body.size)
