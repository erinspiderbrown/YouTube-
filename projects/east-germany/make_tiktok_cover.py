"""TikTok cover (1080x1920) from the user's thumbnail: athlete cropped big in the middle, the photo's own stadium
blurred to fill, the video title in the top third (cream heavy italic, house style)."""
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
import numpy as np
T = Image.open("thumbs/final_user_thumb_HD.png").convert("RGB"); W, H = T.size
crop = T.crop((130, 0, 1095, H)); s = 1080 / crop.width
crop = crop.resize((1080, int(crop.height * s)), Image.LANCZOS)
bg = T.resize((int(W * 1920 / H), 1920), Image.LANCZOS); bx = (bg.width - 1080) // 2 - 200
bg = bg.crop((bx, 0, bx + 1080, 1920)).filter(ImageFilter.GaussianBlur(34)); bg = ImageEnhance.Brightness(bg).enhance(0.55)
C = bg.copy(); y0 = 1920 - crop.height - 60
m = Image.new("L", crop.size, 255); d = ImageDraw.Draw(m)
for i in range(140): d.line([(0, i), (crop.width, i)], fill=int(255 * i / 140)); d.line([(0, crop.height - 1 - i), (crop.width, crop.height - 1 - i)], fill=int(255 * i / 140))
C.paste(crop, (0, y0), m)
FB = "/home/user/YouTube-/tools/fonts/Montserrat-ExtraBoldItalic.ttf"
F = ImageFont.truetype(FB, 112); F2 = ImageFont.truetype(FB, 70)
dr = ImageDraw.Draw(C)
lines = [("WHAT HAPPENED TO", F2, (255, 255, 255)), ("EAST GERMANY'S", F, (250, 240, 214)), ("STEROID", F, (250, 240, 214)), ("ATHLETES?", F, (255, 122, 26))]
y = 230; sh = Image.new("L", C.size, 0); ds = ImageDraw.Draw(sh); pos = []
for t, f, col in lines:
    bb = dr.textbbox((0, 0), t, font=f); w = bb[2] - bb[0]; x = (1080 - w) // 2 - bb[0]
    pos.append((x, y, t, f, col)); ds.text((x + 5, y + 9), t, font=f, fill=220); y += (bb[3] - bb[1]) + 34
C.paste(Image.new("RGB", C.size, (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
for x, y, t, f, col in pos: dr.text((x, y), t, font=f, fill=col)
nz = np.random.default_rng(1).normal(0, 2.0, (1920, 1080, 1)).astype(int)
Image.fromarray(np.clip(np.asarray(C).astype(int) + nz, 0, 255).astype("uint8")).save("thumbs/tiktok_cover.jpg", quality=93)
print(crop.size, y0, y)
