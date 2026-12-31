"""Nelloms 2 thumbnail, user's house style (examples/thumbnails/user_roberts_excuse_so_bad.png): one real photo (the Ohio State
relay finish from the user's own thumbnail for video 1), athlete on the left, dark softened right, 3 lines heavy italic white
with one giant red phrase and a red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"; W, H = 1280, 720
src = Image.open("/home/user/YouTube-/projects/chris-nelloms/thumbnail_user_HD.jpg").convert("RGB")
ph = src.crop((150, 0, 900, 735))
ph = ph.resize((int(ph.width * H / ph.height), H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
ph = ImageEnhance.Contrast(ph).enhance(1.08)
back = src.crop((0, 0, 1100, 735)).resize((W, H)).filter(ImageFilter.GaussianBlur(28))
canvas = back.copy(); canvas.paste(ph, (0, 0)); x1 = ph.width
a = np.asarray(canvas).astype(float); b = np.asarray(back).astype(float)
xx = np.linspace(0, 1, W)[None, :, None]
m = np.clip((x1 / W - xx) / 0.09, 0, 1); img = b * (1 - m) + a * m
dark = np.clip(0.26 + 0.74 * (0.80 - xx) / 0.32, 0.26, 1.0); img = img * dark
bg = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(bg)
def line(txt, y, size, col, right=1250):
    f = ImageFont.truetype(F, size); w = d.textlength(txt, font=f); x = right - w
    for dx, dy in ((5, 7), (3, 4)): d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=col); return x, w
line("HE TURNED", 80, 112, (250, 250, 250))
line("DOWN", 215, 112, (250, 250, 250))
x, w = line("3 YEARS", 345, 158, (232, 18, 26))
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(x + 10 + i * (w - 20) / 100, 575 - 26 * np.sin(i / 100 * np.pi) + i * 0.12) for i in range(101)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=(232, 18, 26, 255), width=int(18 - i * 0.12))
bg = Image.alpha_composite(bg.convert("RGBA"), sw).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else "thumb_nl2.jpg", quality=94); print("ok")
