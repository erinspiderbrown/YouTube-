"""Vertical 1080x1920 TikTok cover from the user's own 16:9 thumbnail (user, 8 Dec 2026).
mode 'single': crop the subject, extend the top with the photo's own blurred background, title in heavy italic white.
mode 'split': the thumbnail's two photos stacked (top/bottom) with a dark seam, title across the seam."""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
W, H = 1080, 1920
F = "/home/user/YouTube-/tools/fonts/Anton-Regular.ttf"

def word(text, size, fill, shear=0.18):
    f = ImageFont.truetype(F, size); b = f.getbbox(text)
    w, h = b[2] - b[0] + int(size * shear) + 40, b[3] - b[1] + 40
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((20 - b[0] + int(size * shear), 20 - b[1]), text, font=f, fill=fill)
    return im.transform(im.size, Image.AFFINE, (1, shear, -shear * h, 0, 1, 0), Image.BICUBIC)

def line(cv, parts, size, y):
    ims = [word(t, size, c) for t, c in parts]; gap = int(size * 0.18)
    tw = sum(i.width for i in ims) + gap * (len(ims) - 1); x = (W - tw) // 2
    for im in ims:
        a = im.split()[3]; sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * 0.8)))
        sh = sh.filter(ImageFilter.GaussianBlur(14)); cv.alpha_composite(sh, (x + 6, y + 10)); cv.alpha_composite(im, (x, y)); x += im.width + gap
    return y + ims[0].height

def fit(img, box_w, box_h):
    s = max(box_w / img.width, box_h / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(2, 70, 2))

def grade(cv):
    a = np.asarray(cv.convert("RGB")).astype(np.float32)
    yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
    vig = 1 - 0.35 * (((xx - W / 2) / (W / 2)) ** 2 * 0.7 + ((yy - H * 0.5) / (H / 2)) ** 2 * 0.5)
    a = a * np.clip(vig, 0.4, 1)[..., None]; a += np.random.default_rng(5).normal(0, 3.5, a.shape)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def single(src, crop, top_h, lines, out):
    ph = Image.open(src).convert("RGB"); sub = ImageEnhance.Contrast(ph.crop(crop)).enhance(1.06)
    s = W / sub.width; sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
    bg = fit(ph.crop(crop), W, H).filter(ImageFilter.GaussianBlur(45)); bg = ImageEnhance.Brightness(bg).enhance(0.45)
    cv = Image.new("RGBA", (W, H)); cv.paste(bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)), (0, 0))
    y0 = H - sub.height if top_h is None else top_h
    m = Image.new("L", sub.size, 255); d = np.asarray(m).astype(np.float32); ramp = np.clip(np.arange(sub.height) / 300, 0, 1)[:, None]
    cv.paste(sub, (0, y0), Image.fromarray((d * ramp).astype(np.uint8)))
    y = lines[0][2]
    for parts, size, yy in lines: line(cv, parts, size, yy)
    grade(cv).save(out, quality=94)

def split(src, top_crop, bot_crop, seam_y, lines, out, band=(780, 1120)):
    ph = Image.open(src).convert("RGB"); b0, b1 = band
    t = fit(ph.crop(top_crop), W, b0); b = fit(ph.crop(bot_crop), W, H - b1)
    bg = fit(ph.crop(top_crop), W, H).filter(ImageFilter.GaussianBlur(50)); bg = ImageEnhance.Brightness(bg).enhance(0.3)
    cv = Image.new("RGBA", (W, H), (0, 0, 0, 255)); cv.paste(bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)), (0, 0))
    def feather(im, top, bot, r=90):
        a = np.full((im.height, im.width), 255, np.float32); y = np.arange(im.height)[:, None]
        if top: a *= np.clip(y / r, 0, 1)
        if bot: a *= np.clip((im.height - 1 - y) / r, 0, 1)
        return Image.fromarray(a.astype(np.uint8))
    tt = t.crop(((t.width - W) // 2, 0, (t.width - W) // 2 + W, b0)); cv.paste(tt, (0, 0), feather(tt, False, True))
    bb = b.crop(((b.width - W) // 2, 0, (b.width - W) // 2 + W, H - b1)); cv.paste(bb, (0, b1), feather(bb, True, False))
    for parts, size, yy in lines: line(cv, parts, size, yy)
    grade(cv).save(out, quality=94)

if __name__ == "__main__":
    which, out = sys.argv[1], sys.argv[2]
    WHITE, RED = (255, 255, 255, 255), (226, 18, 26, 255)
    if which == "martin":
        single("/home/user/YouTube-/projects/roy-martin/thumbnail_user.png", (705, 0, 1465, 941), 560,
               [([("BEFORE", WHITE)], 210, 150), ([("NOAH LYLES...", WHITE)], 190, 380)], out)
    else:
        split("/home/user/YouTube-/projects/chris-nelloms/thumbnail_user_HD.jpg", (150, 0, 1150, 700), (1232, 30, 1672, 560), 960,
              [([("THIS IS", WHITE)], 150, 790), ([("REALLY", WHITE), ("BAD", RED)], 150, 950)], out)
