"""TikTok cover (1080x1920) from a 1280x720 YouTube thumbnail: the subject half fills the width, an arrow can be inpainted
away, the top is the same photo blurred and darkened, and the thumbnail's own two-line title sits in the top third.
python3 tiktok_cover_from_thumb.py THUMB OUT --x0 560 --x1 1280 --arrow x0,y0,x1,y1 --l1 "THEY ALL" --l2 LEFT"""
import argparse, numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
ap = argparse.ArgumentParser(); ap.add_argument("thumb"); ap.add_argument("out")
ap.add_argument("--x0", type=int); ap.add_argument("--x1", type=int); ap.add_argument("--arrow", default="")
ap.add_argument("--l1"); ap.add_argument("--l2"); ap.add_argument("--top", type=int, default=700)
a = ap.parse_args(); W, H = 1080, 1920
src = cv2.resize(cv2.imread(a.thumb), (1280, 720), interpolation=cv2.INTER_AREA)
if a.arrow:
    x0, y0, x1, y1 = map(int, a.arrow.split(","))
    hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV); m = np.zeros(src.shape[:2], np.uint8)
    wh = ((hsv[..., 2] > 170) & (hsv[..., 1] < 70)).astype(np.uint8) * 255
    m[y0:y1, x0:x1] = wh[y0:y1, x0:x1]; m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    src = cv2.inpaint(src, m, 7, cv2.INPAINT_TELEA)
img = Image.fromarray(cv2.cvtColor(src, cv2.COLOR_BGR2RGB))
sub = img.crop((a.x0, 0, a.x1, 720)); s = W / sub.width
sub = sub.resize((W, round(720 * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
bg = img.crop((a.x0, 0, a.x1, 720)).resize((round(sub.width * H / sub.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(38))
bg = ImageEnhance.Brightness(bg).enhance(0.5); cx = bg.width // 2; bg = bg.crop((cx - W // 2, 0, cx + W // 2, H))
cv = bg.copy(); hh = sub.height; ys = np.arange(hh)[:, None]
al = np.clip(ys / 240, 0, 1) * np.clip((hh - 1 - ys) / 160, 0, 1) * np.ones((1, W))
top = min(a.top, H - hh); cv.paste(sub, (0, top), Image.fromarray((al * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.3 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.6) / (H / 2)) ** 2 * 0.5)
c = np.clip((c - 128) * 1.06 + 128, 0, 255) * np.clip(vig, 0.45, 1)[..., None]
c += np.random.default_rng(3).normal(0, 2.0, c.shape)
cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def word(txt, size, col):
    f = ImageFont.truetype(F, size); l, t, r, b = f.getbbox(txt); pad = 40
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=col); return im
def fit(im, maxw):
    k = min(1, maxw / im.width); return im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
def put(im, y):
    x = (W - im.width) // 2; sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.95)))
    cv.alpha_composite(sh, (x + 6, y + 10)); cv.alpha_composite(im, (x, y))
w1 = fit(word(a.l1, 190, (255, 255, 255, 255)), W - 80); w2 = fit(word(a.l2, 300, (232, 18, 26, 255)), W - 60)
put(w1, 170); put(w2, 170 + w1.height - 30)
cv.convert("RGB").save(a.out, quality=94); print("ok")
