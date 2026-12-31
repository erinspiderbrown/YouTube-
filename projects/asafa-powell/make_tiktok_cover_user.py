"""TikTok cover (1080x1920) from the user's "THIS IS BAD" thumbnail: Asafa (right half) fills the width, the arrow is
inpainted away, the top is the same track blurred, and the thumbnail's own title (white THIS IS / red BAD) sits in the top third."""
import sys, numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
W, H = 1080, 1920
src = cv2.imread(sys.argv[1]); out = sys.argv[2]
hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
m = np.zeros(src.shape[:2], np.uint8)
reg = (slice(50, 185), slice(985, 1195))
wh = (hsv[..., 2] > 170) & (hsv[..., 1] < 70)
m[reg] = wh[reg].astype(np.uint8) * 255
m = cv2.dilate(m, np.ones((7, 7), np.uint8))
clean = cv2.inpaint(src, m, 6, cv2.INPAINT_TELEA)
img = Image.fromarray(cv2.cvtColor(clean, cv2.COLOR_BGR2RGB))
x0, x1 = 578, 1280
sub = img.crop((x0, 0, x1, img.height)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
top = 720
bg = img.crop((578, 0, 1280, 720)).resize((W, round(720 * W / 702)), Image.LANCZOS)
bg = bg.resize((round(bg.width * H / bg.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(38))
bg = ImageEnhance.Brightness(bg).enhance(0.55); cx = bg.width // 2; bg = bg.crop((cx - W // 2, 0, cx + W // 2, H))
cv = bg.copy(); hh = sub.height; ys = np.arange(hh)[:, None]; xs = np.arange(W)[None, :]
a = np.clip(ys / 220, 0, 1) * np.clip((hh - 1 - ys) / 140, 0, 1) * np.ones((1, W))
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.3 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.6) / (H / 2)) ** 2 * 0.5)
c = np.clip((c - 128) * 1.06 + 128, 0, 255) * np.clip(vig, 0.45, 1)[..., None]
c += np.random.default_rng(3).normal(0, 2.5, c.shape)
cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/Anton-Regular.ttf"
def word(txt, size, col):
    f = ImageFont.truetype(F, size); l, t, r, b = f.getbbox(txt); pad = 60
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=col)
    k = 0.16; return im.transform(im.size, Image.AFFINE, (1, k, -k * im.height / 2, 0, 1, 0), Image.BICUBIC)
def put(im, xy):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.9)))
    cv.alpha_composite(sh, (xy[0] + 6, xy[1] + 12)); cv.alpha_composite(im, xy)
w1 = word("THIS IS", 230, (255, 255, 255, 255)); w2 = word("BAD", 330, (236, 18, 24, 255))
k = min(1, (W - 60) / max(w1.width, w2.width)); w1 = w1.resize((int(w1.width * k), int(w1.height * k))); w2 = w2.resize((int(w2.width * k), int(w2.height * k)))
put(w1, ((W - w1.width) // 2, 150)); put(w2, ((W - w2.width) // 2, 150 + w1.height - 120))
cv.convert("RGB").save(out, quality=94); print("ok", sub.size, w1.size, w2.size)
