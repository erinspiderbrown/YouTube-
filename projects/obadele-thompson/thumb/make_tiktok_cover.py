"""TikTok cover (1080x1920) from the user's own "9.69 100 M" thumbnail: the Barbados runner (centre) fills the width,
the white arrow is inpainted away, the top is the same track blurred, the thumbnail's own title (white 9.69 / red 100 M) in the top third."""
import sys, numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
W, H = 1080, 1920
src = cv2.imread(sys.argv[1]); out = sys.argv[2]
hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
m = np.zeros(src.shape[:2], np.uint8); reg = (slice(25, 115), slice(430, 575))
m[reg] = ((hsv[..., 2] > 160) & (hsv[..., 1] < 90))[reg].astype(np.uint8) * 255
# the thumbnail's old "9.69 / 100 M" text and its dark glow (right of the runner), redrawn on top instead
box = (slice(270, 410), slice(728, 775)); bb = hsv[box]
txt = (bb[..., 2] < 90) | ((bb[..., 2] > 175) & (bb[..., 1] < 80)) | ((bb[..., 0] < 8) | (bb[..., 0] > 172)) & (bb[..., 1] > 170) & (bb[..., 2] > 150)
m[box] = np.maximum(m[box], txt.astype(np.uint8) * 255)
m = cv2.dilate(m, np.ones((29, 29), np.uint8))
clean = cv2.inpaint(src, m, 7, cv2.INPAINT_NS)
img = Image.fromarray(cv2.cvtColor(clean, cv2.COLOR_BGR2RGB))
x0, x1 = 384, 744
sub = img.crop((x0, 0, x1, img.height)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
top = 430
bg = img.crop((x0, 0, x1, 360)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.5)
cv = bg.copy(); hh = sub.height; ys = np.arange(hh)[:, None]
a = np.clip(ys / 200, 0, 1) * np.clip((hh - 1 - ys) / 60, 0, 1) * np.ones((1, W))
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.3 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.6) / (H / 2)) ** 2 * 0.5)
c = np.clip((c - 128) * 1.06 + 128, 0, 255) * np.clip(vig, 0.45, 1)[..., None]
c += np.random.default_rng(3).normal(0, 2.5, c.shape)
cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def word(txt, size, col):
    f = ImageFont.truetype(F, size); l, t, r, b = f.getbbox(txt); pad = 60
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=col); return im
def put(im, xy):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.95)))
    cv.alpha_composite(sh, (xy[0], xy[1] + 8)); cv.alpha_composite(sh, xy); cv.alpha_composite(im, xy)
w1 = word("9.69", 250, (255, 255, 255, 255)); w2 = word("100 M", 190, (236, 18, 24, 255))
put(w1, ((W - w1.width) // 2, 120)); put(w2, ((W - w2.width) // 2, 110 + w1.height - 85))
cv.convert("RGB").save(out, quality=94); print("ok top", top, w1.size, w2.size)
