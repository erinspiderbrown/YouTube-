"""Hasay thumbnail, modelled on the channel's best (Tuohy 'WHERE DID SHE GO?'): one sharp real photo (Boston 2017, HASAY bib,
David Atkinson / Wikimedia Commons, CC BY-SA 2.0), subject right, cream condensed question left on a soft dark gradient."""
import sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageFilter, ImageEnhance
import thumb_downfall as T
W, H = 1920, 1080
ph = Image.open(sys.argv[1]).convert("RGB")
cv = ph.crop((80, 50, 1751, 990)).resize((W, H), Image.LANCZOS)
cv = ImageEnhance.Brightness(cv).enhance(1.04); cv = ImageEnhance.Contrast(cv).enhance(1.14); cv = ImageEnhance.Color(cv).enhance(1.1)
cv = cv.filter(ImageFilter.UnsharpMask(2, 60, 2))
x = np.arange(W, dtype=np.float32); g1 = np.clip(0.30 + 0.70 * (x / 1050) ** 1.6, 0, 1)
y = np.arange(H, dtype=np.float32); v = 1 - 0.25 * ((y - H / 2) / (H / 2)) ** 2
g = g1[None, :, None] * v[:, None, None]
cv = Image.fromarray((np.asarray(cv).astype(np.float32) * g).clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"; cream = (246, 238, 222, 255)
for t, yy in (("WHERE DID", 250), ("SHE GO?", 470)):
    T.paste_shadow(cv, T.text_img(t, F, 230, cream), (70, yy), 16, 0.85, (5, 8))
cv.convert("RGB").save("thumbnail_HD.jpg", quality=95)
cv.convert("RGB").resize((1280, 720), Image.LANCZOS).save("thumbnail.jpg", quality=93); print("ok")
