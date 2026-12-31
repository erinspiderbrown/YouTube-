"""TikTok cover 1080x1920 from the user's own "BROKE AF" thumbnail (thumb/yt_maxresdefault.jpg, Sydney McLaughlin):
Sydney mid-frame (crop right of the old text/arrow), the photo's own blurred stadium above and below, the thumbnail's
text (white "BROKE" / giant red "AF", heavy italic) in the top third, a crisp white arrow redrawn behind nothing."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P = "/home/user/YouTube-/projects/going-broke"; F = "/home/user/YouTube-/tools/fonts"
W, H = 1080, 1920
src = Image.open(f"{P}/thumb/yt_maxresdefault.jpg").convert("RGB")
import cv2
_a = np.asarray(src).copy(); _m = np.zeros(_a.shape[:2], np.uint8)
_r = _a[285:415, 470:675].astype(int); _m[285:415, 470:675] = ((_r.min(2) > 175)).astype(np.uint8) * 255
_m = cv2.dilate(_m, np.ones((9, 9), np.uint8))
src = Image.fromarray(cv2.inpaint(_a, _m, 9, cv2.INPAINT_TELEA))
x0, x1 = 540, 1260
sub = src.crop((x0, 0, x1, src.height)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 70, 2))
top = 700
bg = src.crop((x0 - 300, 0, x1, src.height)).resize((round((x1 - x0 + 300) * H / src.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(50))
bx = (bg.width - W) // 2; bg = bg.crop((bx, 0, bx + W, H)); bg = ImageEnhance.Brightness(bg).enhance(0.5)
cv = bg.copy(); hh = sub.height; ys = np.arange(hh)[:, None]
xs = np.arange(W)[None, :]
a = np.clip(ys / 260, 0, 1) * np.clip((hh - 1 - ys) / 160, 0, 1) * np.clip((xs - 175) / 70, 0, 1)
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.3 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.55) / (H / 2)) ** 2 * 0.5)
c = c * np.clip(vig, 0.5, 1)[..., None]
c = (c - 128) * 1.05 + 128 + np.random.default_rng(1).normal(0, 3, c.shape)
cv = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
f = ImageFont.truetype(f"{F}/Montserrat-BlackItalic.ttf", 300)
def txt(s, y, fill, size):
    ff = ImageFont.truetype(f"{F}/Montserrat-BlackItalic.ttf", size)
    L = Image.new("RGBA", (W, size + 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2, 40), s, font=ff, fill=fill, anchor="ma")
    sd = L.split()[3].filter(ImageFilter.GaussianBlur(18)); sh = Image.new("RGBA", L.size, (0, 0, 0, 255)); sh.putalpha(sd.point(lambda v: int(v * 0.9)))
    cv.paste(sh, (6, y + 14), sh); cv.paste(L, (0, y), L)
txt("BROKE", 70, (255, 255, 255), 250)
txt("AF", 330, (240, 16, 16), 330)
# crisp arrow from text down toward her face
A = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(A)
pts = [(95 + 70 * t * t, 660 + 300 * t) for t in np.linspace(0, 1, 30)]
d.line(pts, fill=(255, 255, 255, 255), width=16, joint="curve")
ex, ey = pts[-1]; d.polygon([(ex + 58, ey + 18), (ex - 22, ey - 40), (ex - 18, ey + 44)], fill=(255, 255, 255, 255))
sd = A.split()[3].filter(ImageFilter.GaussianBlur(10)); sh = Image.new("RGBA", A.size, (0, 0, 0, 255)); sh.putalpha(sd.point(lambda v: int(v * 0.7)))
cv.paste(sh, (4, 8), sh); cv.paste(A, (0, 0), A)
cv.save(f"{P}/tiktok_cover.jpg", quality=94); print("ok")
