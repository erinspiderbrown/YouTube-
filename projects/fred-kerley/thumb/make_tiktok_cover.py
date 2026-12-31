"""TikTok cover (1080x1920) from the user's Kerley thumbnail: the centre (Fred) fills the width at the bottom,
the top is the thumbnail's own red background blurred, title in the top third (white + red, heavy italic)."""
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
W, H = 1080, 1920
D = "/home/user/YouTube-/projects/fred-kerley/thumb"
img = Image.open(f"{D}/user_thumb.png").convert("RGB")
x0, x1 = 430, 1170
sub = img.crop((x0, 0, x1, img.height)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
top = H - sub.height
bg = img.resize((round(img.width * H / img.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.5); cx = bg.width // 2; bg = bg.crop((cx - W // 2, 0, cx + W // 2, H))
cv = bg.copy(); hh = sub.height; ys = np.arange(hh)[:, None]
a = np.clip(ys / 260, 0, 1) * np.ones((1, W))
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.3 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.6) / (H / 2)) ** 2 * 0.5)
c = np.clip((c - 128) * 1.05 + 128, 0, 255) * np.clip(vig, 0.5, 1)[..., None]
cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def word(txt, size, col):
    f = ImageFont.truetype(F, size); l, t, r, b = f.getbbox(txt); pad = 50
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=col); return im
def put(im, y):
    k = min(1, (W - 70) / im.width); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.9)))
    x = (W - im.width) // 2; cv.alpha_composite(sh, (x + 5, y + 10)); cv.alpha_composite(im, (x, y)); return im.height
y = 120
y += put(word("EVERYBODY", 150, (255, 255, 255, 255)), y) - 70
y += put(word("COUNTED HIM", 120, (255, 255, 255, 255)), y) - 60
put(word("OUT", 260, (226, 20, 30, 255)), y)
cv.convert("RGB").save(f"{D}/tiktok_cover.jpg", quality=94); print("ok", top)
