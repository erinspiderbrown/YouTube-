"""TikTok cover (1080x1920) from the user's thumbnail: the bow (Bolt + Gatlin) big, the thumbnail's own text/arrow removed
(inpainted), the photo blurred to fill, the title in the top third in the thumbnail's own heavy white sans."""
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
import numpy as np, cv2
T = Image.open("thumbnail_user.png").convert("RGB"); W, H = T.size
a = np.asarray(T).copy()
# remove the thumbnail's white title + arrow (top right) so it isn't half-cropped on the cover
reg = np.zeros(a.shape[:2], np.uint8); reg[0:510, 790:1672] = 1
white = (a.min(axis=2) > 200).astype(np.uint8) * reg
white = cv2.dilate(white, np.ones((9, 9), np.uint8))
a = cv2.inpaint(a, white * 255, 9, cv2.INPAINT_TELEA)
T = Image.fromarray(a)
x0, x1 = 300, 1300
crop = T.crop((x0, 0, x1, H)); s = 1080 / crop.width; crop = crop.resize((1080, int(H * s)), Image.LANCZOS)
bg = T.resize((int(W * 1920 / H), 1920), Image.LANCZOS); bx = (bg.width - 1080) // 2
bg = bg.crop((bx, 0, bx + 1080, 1920)).filter(ImageFilter.GaussianBlur(36)); bg = ImageEnhance.Brightness(bg).enhance(0.5)
C = bg.copy(); y0 = 560
m = Image.new("L", crop.size, 255); d = ImageDraw.Draw(m)
for i in range(160): d.line([(0, i), (crop.width, i)], fill=int(255 * i / 160)); d.line([(0, crop.height - 1 - i), (crop.width, crop.height - 1 - i)], fill=int(255 * i / 160))
C.paste(crop, (0, y0), m)
F = ImageFont.truetype("/home/user/YouTube-/tools/fonts/Montserrat-ExtraBoldItalic.ttf", 104)
F2 = ImageFont.truetype("/home/user/YouTube-/tools/fonts/Montserrat-ExtraBoldItalic.ttf", 72)
dr = ImageDraw.Draw(C)
lines = [("THE MAN WHO", F2, (255, 255, 255)), ("RUINED", F, (255, 255, 255)), ("USAIN BOLT'S", F, (255, 255, 255)), ("PERFECT ENDING", F, (255, 196, 40))]
y = 110; sh = Image.new("L", C.size, 0); ds = ImageDraw.Draw(sh); pos = []
for t, f, col in lines:
    bb = dr.textbbox((0, 0), t, font=f); w = bb[2] - bb[0]
    if w > 1010: f = ImageFont.truetype(f.path, int(f.size * 1010 / w)); bb = dr.textbbox((0, 0), t, font=f); w = bb[2] - bb[0]
    x = (1080 - w) // 2 - bb[0]; pos.append((x, y, t, f, col)); ds.text((x + 5, y + 9), t, font=f, fill=230); y += (bb[3] - bb[1]) + 30
C.paste(Image.new("RGB", C.size, (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
for x, y_, t, f, col in pos: dr.text((x, y_), t, font=f, fill=col)
C = ImageEnhance.Contrast(C).enhance(1.05)
nz = np.random.default_rng(1).normal(0, 1.6, (1920, 1080, 1)).astype(int)
Image.fromarray(np.clip(np.asarray(C).astype(int) + nz, 0, 255).astype("uint8")).save("tiktok_cover.jpg", quality=93)
print(crop.size, y0, y)
