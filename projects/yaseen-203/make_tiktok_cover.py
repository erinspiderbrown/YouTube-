"""Vertical TikTok cover for the Yaseen 2:03 video, from the user's own "I WAS WRONG" thumbnail photo.
Inpaint the old arrow and text edges -> tight vertical crop -> extend the top with the photo's own trees
-> grade, vignette, light grain -> title in the thumbnail's style -> crisp arrow redrawn behind the subject.
"""
import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from rembg import remove

P = "/home/user/YouTube-/projects/yaseen-203"
OUT = sys.argv[1] if len(sys.argv) > 1 else f"{P}/tiktok_cover.jpg"
im = cv2.imread(f"{P}/thumbnail_user.png")
m = np.zeros(im.shape[:2], np.uint8); g = im.min(axis=2)
r = (slice(95, 205), slice(560, 735)); m[r] = (g[r] > 170) * 255
r2 = (slice(220, 600), slice(560, 645)); m[r2] = np.maximum(m[r2], ((g[r2] > 170) | (im[r2].max(axis=2) < 45)) * 255)
m = cv2.dilate(m.astype(np.uint8), np.ones((9, 9), np.uint8))
im = cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA)
c = im[:, 610:1250]                                    # 640 x 941
E = 1138 - 941                                         # extend top to 9:16
fl = cv2.GaussianBlur(cv2.flip(c[:E + 80], 0), (0, 0), 14)
canvas = np.zeros((1138, 640, 3), np.uint8); canvas[E:] = c; canvas[:E] = fl[80:]
k = 50; a = np.linspace(0, 1, k)[:, None, None]
blurc = cv2.GaussianBlur(c[:k], (0, 0), 14)
canvas[E:E + k] = (blurc * (1 - a) + c[:k] * a).astype(np.uint8)
img = cv2.resize(canvas, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
img = cv2.addWeighted(img, 1.5, cv2.GaussianBlur(img, (0, 0), 2.2), -0.5, 0)   # sharpen after upscale
f = img.astype(np.float32) / 255                       # grade: contrast + slight warmth, vignette, grain
f = np.clip((f - 0.5) * 1.12 + 0.5, 0, 1); f[..., 2] *= 1.03; f[..., 0] *= 0.97
yy, xx = np.mgrid[0:1920, 0:1080]; v = 1 - 0.45 * (((xx - 540) / 760) ** 2 + ((yy - 900) / 1200) ** 2)
f *= np.clip(v, 0.55, 1)[..., None]
f += np.random.default_rng(3).normal(0, 0.012, f.shape)
base = Image.fromarray(cv2.cvtColor((np.clip(f, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2RGB))
subj = remove(base, only_mask=True)                    # subject mask to put the arrow behind him
subj = subj.point(lambda p: 255 if p > 128 else 0).filter(ImageFilter.GaussianBlur(1.2))

# arrow: from the title down to his face, behind the subject
arrow = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(arrow)
P0, P1, P2 = np.array([95, 395.]), np.array([95, 575.]), np.array([238, 560.])
pts = [tuple((1 - t) ** 2 * P0 + 2 * (1 - t) * t * P1 + t ** 2 * P2) for t in np.linspace(0, 1, 40)]
sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
ds.line([(x + 6, y + 8) for x, y in pts], fill=(0, 0, 0, 170), width=22, joint="curve")
d.line(pts, fill=(255, 255, 255, 255), width=16, joint="curve")
(x1, y1), (x0, y0) = pts[-1], pts[-4]
ang = np.arctan2(y1 - y0, x1 - x0); L = 58
head = [(x1 + 14 * np.cos(ang), y1 + 14 * np.sin(ang)),
        (x1 - L * np.cos(ang - 0.55), y1 - L * np.sin(ang - 0.55)),
        (x1 - L * np.cos(ang + 0.55), y1 - L * np.sin(ang + 0.55))]
ds.polygon([(x + 6, y + 8) for x, y in head], fill=(0, 0, 0, 170)); d.polygon(head, fill=(255, 255, 255, 255))
sh = sh.filter(ImageFilter.GaussianBlur(8))
layer = Image.alpha_composite(sh, arrow)
inv = Image.eval(subj, lambda p: 255 - p)
layer.putalpha(Image.fromarray(np.minimum(np.array(layer.split()[3]), np.array(inv))))
out = Image.alpha_composite(base.convert("RGBA"), layer)

# title in the thumbnail's style: heavy white, soft dark glow, top third
font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 168)
t = Image.new("RGBA", base.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(t)
lines = ["I WAS", "WRONG"]; y = 88
pos = []
for ln in lines:
    bb = dt.textbbox((0, 0), ln, font=font); w = bb[2] - bb[0]
    pos.append(((1080 - w) // 2 - bb[0], y - bb[1])); y += (bb[3] - bb[1]) + 26
glow = Image.new("RGBA", base.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
for (x, yy_), ln in zip(pos, lines): dg.text((x, yy_ + 8), ln, font=font, fill=(0, 0, 0, 230), stroke_width=14, stroke_fill=(0, 0, 0, 230))
glow = glow.filter(ImageFilter.GaussianBlur(16))
for (x, yy_), ln in zip(pos, lines): dt.text((x, yy_), ln, font=font, fill=(255, 255, 255, 255))
out = Image.alpha_composite(Image.alpha_composite(out, glow), t)
out.convert("RGB").save(OUT, quality=95)
print("wrote", OUT)
