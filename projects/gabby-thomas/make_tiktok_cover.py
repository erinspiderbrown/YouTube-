"""Vertical TikTok cover for the Gabby Thomas video, from the user's "THIS IS REALLY BAD" thumbnail photo.
Crop tight on the face, extend the top with the photo's own hair/bokeh (blurred, darkened), grade + grain,
title redrawn in the thumbnail's style (red heavy italic, black outline) in the top third.
"""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

P = "/home/user/YouTube-/projects/gabby-thomas"
im = cv2.imread(f"{P}/thumbnail_user_really_bad.png")       # 1670 x 941, title baked in on the left
x0, W = 718, 709
c = im[:, x0:x0 + W]
E = int(round(W * 16 / 9)) - c.shape[0]
fl = cv2.GaussianBlur(cv2.flip(c[:E + 80], 0), (0, 0), 22)
canvas = np.zeros((c.shape[0] + E, W, 3), np.uint8); canvas[E:] = c; canvas[:E] = fl[80:]
k = 70; a = np.linspace(0, 1, k)[:, None, None]
canvas[E:E + k] = (cv2.GaussianBlur(c[:k], (0, 0), 22) * (1 - a) + c[:k] * a).astype(np.uint8)
g = np.linspace(0.45, 1.0, E)[:, None, None]; canvas[:E] = (canvas[:E] * g).astype(np.uint8)
img = cv2.resize(canvas, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
img = cv2.addWeighted(img, 1.45, cv2.GaussianBlur(img, (0, 0), 2.0), -0.45, 0)
f = img.astype(np.float32) / 255
f = np.clip((f - 0.5) * 1.1 + 0.5, 0, 1)
yy, xx = np.mgrid[0:1920, 0:1080]; v = 1 - 0.4 * (((xx - 540) / 780) ** 2 + ((yy - 1100) / 1250) ** 2)
f *= np.clip(v, 0.55, 1)[..., None]
f += np.random.default_rng(5).normal(0, 0.011, f.shape)
out = Image.fromarray(cv2.cvtColor((np.clip(f, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")

font = ImageFont.truetype("/home/user/YouTube-/tools/fonts/Anton-Regular.ttf", 205)
lines = ["THIS IS", "REALLY BAD"]
t = Image.new("RGBA", (1600, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
y = 40; boxes = []
for ln in lines:
    bb = d.textbbox((0, 0), ln, font=font); boxes.append((ln, bb, y)); y += bb[3] - bb[1] + 22
glow = Image.new("RGBA", t.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
for ln, bb, yy_ in boxes:
    x = (1600 - (bb[2] - bb[0])) // 2 - bb[0]
    dg.text((x, yy_ - bb[1] + 6), ln, font=font, fill=(0, 0, 0, 255), stroke_width=22, stroke_fill=(0, 0, 0, 255))
glow = glow.filter(ImageFilter.GaussianBlur(10))
for ln, bb, yy_ in boxes:
    x = (1600 - (bb[2] - bb[0])) // 2 - bb[0]
    d.text((x, yy_ - bb[1]), ln, font=font, fill=(255, 12, 12, 255), stroke_width=9, stroke_fill=(0, 0, 0, 255))
t = Image.alpha_composite(glow, t)
t = t.transform(t.size, Image.AFFINE, (1, 0.18, -80, 0, 1, 0), resample=Image.BICUBIC)   # italic lean
t = t.crop(t.getbbox()); s = min(1000 / t.width, 1.0); t = t.resize((int(t.width * s), int(t.height * s)), Image.LANCZOS)
out.alpha_composite(t, ((1080 - t.width) // 2, 150))
out.convert("RGB").save(f"{P}/tiktok_cover.jpg", quality=95)
print("ok", E)
