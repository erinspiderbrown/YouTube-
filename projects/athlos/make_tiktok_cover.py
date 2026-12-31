"""TikTok cover 1080x1920 from the user's own YouTube thumbnail ("This Is Evil.", Ohanian with puppet strings on
Sha'Carri / Tara / Gabby; thumb/yt_current.jpg). One photo: crop Ohanian + hand + Sha'Carri + Tara to fill the width,
the photo's own dark stadium blurred and extended above, the old text inpainted out and redrawn big in the top third."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = "/home/user/YouTube-/projects/athlos"; F = "/home/user/YouTube-/tools/fonts"
W, H = 1080, 1920
src = np.asarray(Image.open(f"{P}/thumb/yt_current.jpg").convert("RGB")).copy()
# remove the old "This Is / Evil." text (white + red) from the jacket area
reg = src[400:715, 0:430].astype(int)
white = reg.min(2) > 170
red = (reg[..., 0] > 150) & (reg[..., 1] < 90) & (reg[..., 2] < 90)
m = np.zeros(src.shape[:2], np.uint8); m[400:715, 0:430] = ((white | red) * 255).astype(np.uint8)
m = cv2.dilate(m, np.ones((11, 11), np.uint8))
src = cv2.inpaint(src, m, 15, cv2.INPAINT_TELEA)
img = Image.fromarray(src)
x0, x1 = 120, 1000
sub = img.crop((x0, 0, x1, 720)); s = W / sub.width
sub = sub.resize((W, round(720 * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.0, 60, 2))
top = 700
# background: the same photo, blurred and darkened, filling the frame
bg = img.resize((round(1280 * H / 720), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(45))
bx = (bg.width - W) // 2; bg = bg.crop((bx, 0, bx + W, H))
b = np.asarray(bg).astype(np.float32) * 0.3
cv = Image.fromarray(b.astype(np.uint8))
hh = sub.height; ys = np.arange(hh)[:, None]
a = np.clip(ys / 230, 0, 1) * np.clip((hh - 1 - ys) / 110, 0, 1) * np.ones((1, W))
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.28 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.55) / (H / 2)) ** 2 * 0.5)
c = c * np.clip(vig, 0.5, 1)[..., None]
c = (c - 128) * 1.06 + 128 + np.random.default_rng(1).normal(0, 2.5, c.shape)
cv = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
def txt(s, y, fill, size):
    ff = ImageFont.truetype(f"{F}/LibreFranklin-ExtraBold.ttf", size)
    L = Image.new("RGBA", (W, size + 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2, 40), s, font=ff, fill=fill, anchor="ma")
    sd = L.split()[3].filter(ImageFilter.GaussianBlur(18)); sh = Image.new("RGBA", L.size, (0, 0, 0, 255)); sh.putalpha(sd.point(lambda v: int(v * 0.9)))
    cv.paste(sh, (6, y + 14), sh); cv.paste(L, (0, y), L)
txt("This Is", 110, (255, 255, 255), 200)
txt("Evil.", 320, (236, 20, 20), 290)
cv.save(f"{P}/tiktok_cover.jpg", quality=94); print("ok")
