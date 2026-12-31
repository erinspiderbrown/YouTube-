"""Hunter Woodhall thumbnail, user's red/white style: one real sharp photo (Drake Relays press zone, April 2025, side-eye smirk),
face on the right, its own backdrop darkened and softened on the left, 3 lines heavy italic: white HUNTER / FINALLY + giant red EXPOSED, red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
D = "/home/user/YouTube-/projects/hunter-woodhall/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1280, 720
src = Image.open(f"{D}/src_drake25.png").convert("RGB")
face = src.crop((620, 0, 1700, 1080)).resize((720, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 110, 2))
face = ImageEnhance.Contrast(face).enhance(1.15); face = ImageEnhance.Color(face).enhance(0.92)
back = src.resize((W, H)).filter(ImageFilter.GaussianBlur(26))
canvas = back.copy(); canvas.paste(face, (W - face.width, 0))
a = np.asarray(canvas).astype(float); b = np.asarray(back).astype(float)
xx = np.linspace(0, 1, W)[None, :, None]
m = np.clip((xx - (W - face.width) / W) / 0.10, 0, 1)
img = b * (1 - m) + a * m
dark = np.clip(0.22 + 0.78 * (xx - 0.25) / 0.40, 0.22, 1.0)
yy, x2 = np.mgrid[0:H, 0:W]; vig = np.clip(1.25 - 0.55 * np.sqrt(((x2 - 900) / 900) ** 2 + ((yy - 300) / 700) ** 2), 0.55, 1)[..., None]
img = img * dark * vig
bg = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
# red swoosh under EXPOSED
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(40 + i * 6.4, 625 - 26 * np.sin(np.pi * i / 100) + i * 0.15) for i in range(101)]
for k, (x, y) in enumerate(pts): r = 4 + 9 * np.sin(np.pi * k / 100); sd.ellipse((x - r, y - r, x + r, y + r), fill=(232, 18, 26, 255))
bg = Image.alpha_composite(bg, sw)
d = ImageDraw.Draw(bg)
def line(txt, y, size, col, x=46):
    f = ImageFont.truetype(F, size)
    for dx, dy in ((6, 8), (3, 4)): d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
line("HUNTER", 70, 118, (250, 250, 250))
line("FINALLY", 205, 118, (250, 250, 250))
print(line("EXPOSED", 360, 168, (232, 18, 26)))
bg.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else f"{D}/thumb_hw.jpg", quality=94); print("ok")
