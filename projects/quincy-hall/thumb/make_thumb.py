"""Quincy Hall thumbnail, user's house style (examples/thumbnails/user_roberts_excuse_so_bad.png): one real photo (Budapest 2023,
from the Footprints recap, caption/logo cropped off), athlete on the right, dark softened left, 3 lines heavy italic white
with one giant red word and a red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/quincy-hall/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/fp_7.png").convert("RGB")
ph = src.crop((420, 40, 1260, 900))                       # Quincy + stadium, above the burned caption
ph = ph.resize((int(ph.width * H / ph.height), H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 110, 2))
ph = ImageEnhance.Contrast(ph).enhance(1.12)
back = src.crop((420, 40, 1260, 900)).resize((W, H)).filter(ImageFilter.GaussianBlur(24))
canvas = back.copy(); x0 = W - ph.width + 60; canvas.paste(ph, (x0, 0))
a = np.asarray(canvas).astype(float); b = np.asarray(back).astype(float)
xx = np.linspace(0, 1, W)[None, :, None]
m = np.clip((xx - x0 / W) / 0.10, 0, 1); img = b * (1 - m) + a * m
dark = np.clip(0.28 + 0.72 * (xx - 0.25) / 0.35, 0.28, 1.0); img = img * dark
bg = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x=44):
    f = ImageFont.truetype(F, size)
    for dx, dy in ((5, 7), (3, 4)): d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
line("WHAT", 70, 120, (250, 250, 250))
bb = line("HAPPENED", 205, 150, (232, 18, 26))
line("TO HIM?", 385, 120, (250, 250, 250))
# red swoosh under the block
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(50 + i * 6, 560 - 30 * np.sin(i / 100 * np.pi) + i * 0.15) for i in range(101)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=(232, 18, 26, 255), width=int(18 - i * 0.12))
bg = Image.alpha_composite(bg.convert("RGBA"), sw).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_qh.jpg", quality=94); print("ok")
