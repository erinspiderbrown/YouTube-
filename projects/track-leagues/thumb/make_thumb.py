"""Track leagues thumbnail, user's house style (examples/thumbnails/user_roberts_excuse_so_bad.png): one real sharp frame
(Michael Johnson, The Telegraph interview, 2026; logo cropped out), subject left on his own dark background, 3 lines heavy
italic white with one giant red word and a red swoosh."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"; W, H = 1280, 720
src = Image.open("/home/user/YouTube-/projects/track-leagues/thumb/mj_telegraph_1428.png").convert("RGB")
import cv2
fr = np.asarray(src).astype(np.uint8).copy()
mk = np.zeros(fr.shape[:2], np.uint8); mk[18:112, 900:1270] = 255   # the Telegraph wordmark: paint it out with the backdrop
fr = cv2.inpaint(fr, mk, 9, cv2.INPAINT_TELEA)

SH = 420   # move him to the left third
img = np.zeros((H, W, 3))
img[:, :W - SH] = fr[:, SH:].astype(float)
edge = cv2.GaussianBlur(fr[:, -60:].astype(np.float32), (0, 0), 25).mean(1, keepdims=True)
img[:, W - SH:] = edge   # extend his own backdrop to the right
img = img.astype(np.float32)
sm = cv2.GaussianBlur(img, (0, 0), 30); xx = np.linspace(0, 1, W)[None, :, None]
k = np.clip((xx - 0.52) / 0.12, 0, 1); img = img * (1 - k) + sm * k   # soften the backdrop behind the words
pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 110, 2))
pil = ImageEnhance.Contrast(pil).enhance(1.12); img = np.asarray(pil).astype(float)
yy = np.linspace(-1, 1, H)[:, None, None]; img *= (1 - 0.22 * yy ** 2) * (1 - 0.45 * np.clip(xx - 0.5, 0, 1))
bg = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(bg)
def line(txt, y, size, col, right=1250):
    f = ImageFont.truetype(F, size); w = d.textlength(txt, font=f); x = right - w
    for dx, dy in ((6, 8), (3, 4)): d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=col); return x, w
line("WHY EVERY", 85, 104, (250, 250, 250))
line("LEAGUE", 210, 118, (250, 250, 250))
x, w = line("FAILS", 335, 205, (232, 18, 26))
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(x + 10 + i * (w - 20) / 100, 600 - 26 * np.sin(i / 100 * np.pi) + i * 0.12) for i in range(101)]
for i in range(len(pts) - 1): sd.line([pts[i], pts[i + 1]], fill=(232, 18, 26, 255), width=int(18 - i * 0.12))
bg = Image.alpha_composite(bg.convert("RGBA"), sw).convert("RGB")
bg.save(sys.argv[1] if len(sys.argv) > 1 else "thumb_tl.jpg", quality=94); print("ok")
