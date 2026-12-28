"""TikTok cover (1080x1920) from the live YouTube thumbnail: subject fills the width, wall extended upward, thumbnail's own words on top.
python3 make_tiktok_cover.py THUMB OUT X0 X1 "WORD:height:w|r" ..."""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
th, out, x0, x1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); W, H = 1080, 1920
img = Image.open(th).convert("RGB"); q = img.width / 1280; hh = round(720 * W / (x1 - x0))   # crop given in 1280-wide units, any source size
sub = np.asarray(img.crop((round(x0 * q), 0, round(x1 * q), img.height)).resize((W, hh), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))).astype(np.float32)
top = H - hh
row = sub[:8].mean(0)                                   # the photo's own top edge, carried up
k = 61; pad = np.pad(row, ((k // 2, k // 2), (0, 0)), "edge")
row = np.stack([np.convolve(pad[:, c], np.ones(k) / k, "valid") for c in range(3)], 1)
c = np.zeros((H, W, 3), np.float32); c[:top + 24] = row[None]
a = np.clip(np.arange(hh) / 24, 0, 1)[:, None, None]; c[top:] = c[top:] * (1 - a) + sub * a
yy = np.arange(H)[:, None, None]
c *= 0.30 + 0.70 * np.clip((yy - 250) / (top + 60 - 250), 0, 1) ** 1.3
c = (c - 128) * 1.05 + 128; c *= 1 - 0.5 * np.clip((yy - 1450) / 470, 0, 1)
c += np.random.default_rng(3).normal(0, 1.5, c.shape); cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"; y = 45
for arg in sys.argv[5:]:
    t, h, col = arg.split(":"); f = ImageFont.truetype(F, 300); l, tt, r, b = f.getbbox(t); p = 60
    im = Image.new("RGBA", (r - l + 2 * p, b - tt + 2 * p)); ImageDraw.Draw(im).text((p - l, p - tt), t, font=f, stroke_width=22, stroke_fill=(0, 0, 0, 255), fill=(250, 250, 250, 255) if col == "w" else (240, 12, 18, 255))
    k = min(int(h) / (b - tt), (W - 110) / (r - l)); v = min(1.45, int(h) / ((b - tt) * k)); im = im.resize((int(im.width * k), int(im.height * k * v)), Image.LANCZOS); x = (W - im.width) // 2
    sh = Image.new("RGBA", im.size); sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(16)))
    cv.alpha_composite(sh, (max(0, x + 5), y + 8)); cv.alpha_composite(im, (max(0, x), y)); y += int((b - tt) * k * v) + 40
cv.convert("RGB").save(out, quality=94)
