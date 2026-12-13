"""TikTok cover (1080x1920) from the user's own YouTube thumbnail (Jerome Young, Paris 2003, "FINALLY EXPOSED"):
the photo's text is removed (inpainted into the bokeh crowd), Jerome fills the width, the top is the same photo blurred,
and the thumbnail's own title (white FINALLY / red EXPOSED, heavy condensed italic) sits in the top third."""
import sys, numpy as np, cv2
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
W, H = 1080, 1920
src = cv2.imread(sys.argv[1]); out = sys.argv[2]
hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
reg = np.zeros(src.shape[:2], np.uint8); reg[380:780, 815:1672] = 1
white = (hsv[..., 2] > 200) & (hsv[..., 1] < 60)
red = ((hsv[..., 0] < 8) | (hsv[..., 0] > 172)) & (hsv[..., 1] > 150) & (hsv[..., 2] > 120)
dark = hsv[..., 2] < 70                                           # text shadow
m = ((white | red) & (reg > 0)).astype(np.uint8) * 255
m = cv2.dilate(m, np.ones((27, 27), np.uint8))
clean = cv2.inpaint(src, m, 9, cv2.INPAINT_TELEA)
bl = cv2.GaussianBlur(clean, (0, 0), 30); mm = np.clip(cv2.GaussianBlur(m, (0, 0), 25) * 1.6, 0, 255)[..., None] / 255.0
clean = (clean * (1 - mm) + bl * mm).astype(np.uint8)
cv2.imwrite(out.replace(".jpg", "_clean.jpg"), clean)
img = Image.fromarray(cv2.cvtColor(clean, cv2.COLOR_BGR2RGB))
x0, x1 = 20, 1320
sub = img.crop((x0, 0, x1, img.height)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
top = 700
bg = img.resize((round(img.width * H / img.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.55); cx = round(((x0 + x1) / 2) * H / img.height)
bg = bg.crop((cx - W // 2, 0, cx + W // 2, H))
cv = bg.copy()
hh = sub.height; ys = np.arange(hh)[:, None]; xs = np.arange(W)[None, :]
a = np.clip(ys / 220, 0, 1) * np.clip((hh - 1 - ys) / 160, 0, 1) * np.ones((1, W))
a = np.minimum(a, np.clip(np.minimum(xs, W - 1 - xs) / 40, 0, 1))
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
    k = 0.18; return im.transform(im.size, Image.AFFINE, (1, k, -k * im.height / 2, 0, 1, 0), Image.BICUBIC)
def put(im, xy):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.85)))
    cv.alpha_composite(sh, (xy[0] + 6, xy[1] + 12)); cv.alpha_composite(im, xy)
w1 = word("FINALLY", 250, (255, 255, 255, 255)); w2 = word("EXPOSED", 250, (236, 18, 24, 255))
k = min(1, (W - 40) / max(w1.width, w2.width)); w1 = w1.resize((int(w1.width * k), int(w1.height * k)), Image.LANCZOS); w2 = w2.resize((int(w2.width * k), int(w2.height * k)), Image.LANCZOS)
put(w1, ((W - w1.width) // 2, 170)); put(w2, ((W - w2.width) // 2, 170 + w1.height - 130))
cv.convert("RGB").save(out, quality=94); print("ok", sub.size, top)
