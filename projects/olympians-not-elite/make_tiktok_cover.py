"""TikTok cover 1080x1920 from the user's own YouTube thumbnail ("fake Olympian", Boling in the USA relay kit).
One photo: crop Boling to fill the width, face mid-frame; the photo's own blurred stadium extends above and below;
the thumbnail's title redrawn big in the top third (red "fake" over white "Olympian", heavy italic); no arrow (no room above the head)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = "/home/user/YouTube-/projects/olympians-not-elite"; F = "/home/user/YouTube-/tools/fonts"
W, H = 1080, 1920
img = Image.open(f"{P}/thumb/user_thumb_fake_olympian.jpg").convert("RGB")
sub = img.crop((0, 0, 690, 720)); s = W / sub.width
sub = sub.resize((W, round(720 * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.0, 60, 2))
top = 640
bg = img.resize((round(1280 * H / 720), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bx = (bg.width - W) // 2; bg = bg.crop((bx, 0, bx + W, H))
cv = Image.fromarray((np.asarray(bg).astype(np.float32) * 0.42).astype(np.uint8))
hh = sub.height; ys = np.arange(hh)[:, None]
a = np.clip(ys / 260, 0, 1) * np.clip((hh - 1 - ys) / 140, 0, 1) * np.ones((1, W))
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.28 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.55) / (H / 2)) ** 2 * 0.5)
c = c * np.clip(vig, 0.5, 1)[..., None]
c = (c - 128) * 1.06 + 128 + np.random.default_rng(1).normal(0, 2.0, c.shape)
cv = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
def txt(s, y, fill, size):
    ff = ImageFont.truetype(f"{F}/Montserrat-BlackItalic.ttf", size)
    L = Image.new("RGBA", (W, size + 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2, 40), s, font=ff, fill=fill, anchor="ma")
    sd = L.split()[3].filter(ImageFilter.GaussianBlur(16)); sh = Image.new("RGBA", L.size, (0, 0, 0, 255)); sh.putalpha(sd.point(lambda v: int(v * 0.9)))
    cv.paste(sh, (6, y + 12), sh); cv.paste(L, (0, y), L)
txt("fake", 90, (236, 20, 20), 300)
txt("Olympian", 400, (255, 255, 255), 190)
cv.save(f"{P}/tiktok_cover.jpg", quality=94); print("ok")
