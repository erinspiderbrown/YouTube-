"""Vertical TikTok cover for Roy Martin (Webb recipe): the thumbnail's real photo (USA vest, B&W warm tone) at full width,
face mid-frame; the top is extended with the photo's own background (blurred, darkened, feathered seam);
title in the thumbnail's own style (cream Bebas + copper line) in the top third; vignette + light grain."""
import sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import thumb_downfall as T
W, H = 1080, 1920
ph = Image.open(sys.argv[1]).convert("RGB"); out = sys.argv[2]
g = ImageOps.autocontrast(ImageOps.grayscale(ph.filter(ImageFilter.MedianFilter(3))), cutoff=1)
g = g.point(lambda v: int(255 * (v / 255) ** 0.85)); g = ImageEnhance.Contrast(g).enhance(1.2)
s = W / g.width; g = g.resize((W, int(g.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
a = np.asarray(g).astype(np.float32) / 255; tone = np.stack([a * 1.04, a, a * 0.93], -1)
photo = (tone * 255).clip(0, 255).astype(np.uint8)
y0 = H - photo.shape[0]
bg = Image.fromarray(photo).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
cv = np.asarray(bg).astype(np.float32) * 0.35
ph_ = photo.astype(np.float32); m = np.clip((np.arange(photo.shape[0]) - 0) / 380, 0, 1)[:, None, None]
cv[y0:] = cv[y0:] * (1 - m) + ph_ * m
yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.45 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.55) / (H / 2)) ** 2 * 0.5)
top = 0.35 + 0.65 * np.clip((yy - 250) / 700, 0, 1)   # darker top for the title
cv = cv * np.clip(vig, 0.3, 1)[..., None] * top[..., None]
cv += np.random.default_rng(3).normal(0, 5, cv.shape)
cv = Image.fromarray(cv.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"; cream = (246, 238, 222, 255); copper = (226, 136, 66, 255)
def center(img, y, sh=16): T.paste_shadow(cv, img, ((W - img.width) // 2, y), sh, 0.85, (5, 8))
center(T.text_img("AMERICA", F, 230, cream), 190)
center(T.text_img("FORGOT HIM", F, 200, cream), 410)
center(T.text_img("20.13 · HIS RECORD LASTED 31 YEARS", F, 62, copper), 640, 10)
cv.convert("RGB").save(out, quality=94); print("ok", y0)
