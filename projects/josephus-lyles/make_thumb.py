"""Josephus thumbnail: the real key-to-the-city frame (DC News Now, Oct 2022), Josephus in colour, Noah pushed into shadow
(the 'next lane over' idea), big cream Bebas question at the bottom (the channel's best-CTR layout)."""
import sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageFilter, ImageEnhance
import thumb_downfall as T
W, H = 1920, 1080
src = Image.open(sys.argv[1]).convert("RGB"); out = sys.argv[2] if len(sys.argv) > 2 else "."
x0, y0, cw = 20, 30, 930
ph = src.crop((x0, y0, x0 + cw, y0 + int(cw * 9 / 16))).resize((W, H), Image.LANCZOS)
ph = ph.filter(ImageFilter.UnsharpMask(2.2, 90, 2)); ph = ImageEnhance.Contrast(ph).enhance(1.12)
a = np.asarray(ph).astype(np.float32)
gray = a.mean(-1, keepdims=True).repeat(3, -1)
x = np.arange(W, dtype=np.float32); y = np.arange(H, dtype=np.float32)
m = np.clip((x - 720) / 240, 0, 1)[None, :, None]            # Josephus (left) colour, Noah and the rest -> shadow
a = a * (1 - m) + (gray * 0.42 + np.array([4, 8, 18])) * m
a *= (1 - 0.55 * np.clip((y - 560) / 420, 0, 1) ** 1.3)[:, None, None]   # dark floor for the type
a *= (1 - 0.25 * ((x - W * 0.3) / W) ** 2)[None, :, None]
cv = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"; cream = (246, 238, 222, 255); amber = (232, 163, 61, 255)
T.paste_shadow(cv, T.text_img("WHAT HAPPENED TO", F, 120, amber), (70, 690), 10, 0.85, (4, 6))
T.paste_shadow(cv, T.text_img("NOAH'S BROTHER?", F, 250, cream), (60, 790), 16, 0.9, (5, 8))
cv.convert("RGB").save(f"{out}/thumbnail_HD.jpg", quality=95)
cv.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{out}/thumbnail.jpg", quality=93); print("ok")
