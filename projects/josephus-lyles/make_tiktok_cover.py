"""TikTok cover (1080x1920) from the YouTube thumbnail's real photo (DC News Now key-to-the-city frame):
Josephus in colour, Noah in shadow, top extended with the photo's own blurred background, the thumbnail's
cream Bebas question in the top third."""
import sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageFilter, ImageEnhance
import thumb_downfall as T
W, H = 1080, 1920
src = Image.open(sys.argv[1]).convert("RGB"); out = sys.argv[2]
x0, y0, x1, y1 = 0, 0, 800, 810                       # above the station's lower third
sub = src.crop((x0, y0, x1, y1)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 90, 2))
sub = ImageEnhance.Contrast(sub).enhance(1.12)
a = np.asarray(sub).astype(np.float32); gray = a.mean(-1, keepdims=True).repeat(3, -1)
x = np.arange(W, dtype=np.float32)
m = np.clip(((x / s + x0) - 395) / 120, 0, 1)[None, :, None]          # Noah and right side -> shadow
a = a * (1 - m) + (gray * 0.42 + np.array([4, 8, 18])) * m
sub = Image.fromarray(a.clip(0, 255).astype(np.uint8))
top = H - sub.height
bg = src.crop((x0, y0, x1, y1)).resize((round(H * 800 / 810), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(50))
bg = ImageEnhance.Brightness(bg).enhance(0.35); bg = bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H))
cv = Image.new("RGB", (W, H)); cv.paste(bg, (0, 0))
ramp = np.clip(np.arange(sub.height) / 320, 0, 1)[:, None] * np.ones((1, W)) * 255
cv.paste(sub, (0, top), Image.fromarray(ramp.astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.32 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.55) / (H / 2)) ** 2 * 0.5)
c *= np.clip(vig, 0.4, 1)[..., None]; c += np.random.default_rng(3).normal(0, 3, c.shape)
cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"; cream = (246, 238, 222, 255); amber = (232, 163, 61, 255)
for txt, size, col, y in [("WHAT HAPPENED TO", 150, amber, 300), ("NOAH'S", 300, cream, 440), ("BROTHER?", 300, cream, 700)]:
    im = T.text_img(txt, F, size, col); T.paste_shadow(cv, im, ((W - im.width) // 2, y), 16, 0.9, (5, 8))
cv.convert("RGB").save(out, quality=94); print("ok", top)
