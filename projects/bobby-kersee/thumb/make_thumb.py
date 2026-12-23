"""Bobby Kersee thumbnail, user's own style (THIS IS BAD): one real sharp photo (CITIUS MAG interview frame, June 2024), face on the right,
background darkened and softened on the left, 2 lines heavy italic: white "THEY ALL" + giant red "LEFT", white arrow at him."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/bobby-kersee/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/k_186.png").convert("RGB")
face = src.crop((250, 0, 1100, 720)).filter(ImageFilter.UnsharpMask(2, 120, 2))
face = ImageEnhance.Contrast(face).enhance(1.12); face = ImageEnhance.Color(face).enhance(0.9)
back = src.resize((W, H)).filter(ImageFilter.GaussianBlur(22))      # its own stadium, softened, as the left side
canvas = back.copy(); canvas.paste(face, (W - face.width, 0))
a = np.asarray(canvas).astype(float); b = np.asarray(back).astype(float)
xx = np.linspace(0, 1, W)[None, :, None]
m = np.clip((xx - (W - face.width) / W) / 0.12, 0, 1)
img = b * (1 - m) + a * m
dark = np.clip(0.30 + 0.70 * (xx - 0.2) / 0.4, 0.30, 1.0)
yy, x2 = np.mgrid[0:H, 0:W]; vig = np.clip(1.25 - 0.55 * np.sqrt(((x2 - 860) / 900) ** 2 + ((yy - 300) / 700) ** 2), 0.55, 1)[..., None]
img = img * dark * vig
bg = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x=48):
    f = ImageFont.truetype(F, size)
    for dx, dy in ((5, 7), (3, 4)): d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
line("THEY ALL", 110, 128, (250, 250, 250))
line("LEFT", 270, 250, (232, 18, 26))
# white arrow pointing at his face
ar = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ad = ImageDraw.Draw(ar)
x0, y0, x1, y1 = 1230, 90, 1130, 190
ad.line([(x0, y0), (x1, y1)], fill=(255, 255, 255, 255), width=16)
v = np.array([x1 - x0, y1 - y0], float); v /= np.linalg.norm(v); n = np.array([-v[1], v[0]])
tip = np.array([x1, y1]) + v * 22; base = np.array([x1, y1]) - v * 30
ad.polygon([tuple(tip), tuple(base + n * 34), tuple(base - n * 34)], fill=(255, 255, 255, 255))
bg = Image.alpha_composite(bg.convert("RGBA"), ar).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_bk.jpg", quality=94); print("ok")
