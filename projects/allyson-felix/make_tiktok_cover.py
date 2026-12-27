"""TikTok cover (1080x1920) from the live YouTube thumbnail: the subject side fills the width, the thumbnail's own words go in the top third.
python3 make_tiktok_cover.py THUMB OUT X0 X1 "WORDS:height:color" ...   (color w or r)"""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
th, out, x0, x1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); W, H = 1080, 1920
img = Image.open(th).convert("RGB"); s = W / (x1 - x0)
sub = img.crop((x0, 0, x1, 720)).resize((W, round(720 * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
strip = img.crop((x0, 0, x1, 12)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(90))
bg = ImageEnhance.Brightness(strip).enhance(0.55); hh = sub.height; ys = np.arange(hh)[:, None]
al = np.clip(ys / 170, 0, 1) * np.ones((1, W)); bg.paste(sub, (0, H - hh), Image.fromarray((al * 255).astype(np.uint8)))
c = np.asarray(bg).astype(np.float32); yy = np.arange(H)[:, None]
c = (c - 128) * 1.05 + 128; c *= 1 - 0.55 * np.clip((yy - 1450) / 470, 0, 1)[..., None]
c += np.random.default_rng(3).normal(0, 1.5, c.shape); cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"; y = 180
for a in sys.argv[5:]:
    t, h, col = a.split(":"); f = ImageFont.truetype(F, 300); l, tt, r, b = f.getbbox(t); p = 60
    im = Image.new("RGBA", (r - l + 2 * p, b - tt + 2 * p)); ImageDraw.Draw(im).text((p - l, p - tt), t, font=f, stroke_width=22, stroke_fill=(0, 0, 0, 255), fill=(250, 250, 250, 255) if col == "w" else (240, 12, 18, 255))
    k = min(int(h) / (b - tt), (W - 70) / (r - l)); v = min(1.75, int(h) / ((b - tt) * k)); im = im.resize((int(im.width * k), int(im.height * k * v)), Image.LANCZOS); x = (W - im.width) // 2
    sh = Image.new("RGBA", im.size); sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(16)))
    cv.alpha_composite(sh, (max(0, x + 5), y + 8)); cv.alpha_composite(im, (max(0, x), y)); y += int((b - tt) * k * v) + 45
cv.convert("RGB").save(out, quality=94)
