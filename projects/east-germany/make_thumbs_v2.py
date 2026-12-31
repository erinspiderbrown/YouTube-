"""East Germany thumbnails in the reference video's style (Into the Shadows, qZ5T3U6eHbo):
near-black background with faint figures, huge distressed off-white condensed words (2 lines) on the left,
a real archive frame of the athlete in the GDR vest on the right, a hand-drawn red arrow at the face.
Real frames only: Heidi Krieger, 1986 European Championships (krieger_1986 clip, t=60/27/510 s); court crowd = AP 1998 trial.
python3 make_thumbs_v2.py THUMBDIR OUTDIR"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

src, out = sys.argv[1], sys.argv[2]
W, H = 1920, 1080
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/fonts/Anton-Regular.ttf")
rng = np.random.default_rng(3)


def background():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.full((H, W, 3), 14, np.float32)
    court = Image.open(f"{src}/k/court.jpg").convert("L").crop((0, 40, 560, 360))  # drop AP bug at top-right
    court = court.resize((1400, 800), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
    c = np.zeros((H, W), np.float32); c[280:1080, 520:1920] = np.asarray(court, np.float32)
    c = np.asarray(Image.fromarray(c.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)), np.float32) * np.clip((np.arange(W)[None, :] - 520) / 300, 0, 1) * np.clip((np.arange(H)[:, None] - 280) / 250, 0, 1)
    base += (c * 0.16)[..., None]
    n = Image.fromarray((rng.normal(128, 40, (H // 8, W // 8))).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    base *= (0.85 + 0.3 * np.asarray(n, np.float32) / 255)[..., None]
    vig = np.clip(1 - 0.7 * (((x - W * 0.55) / W) ** 2 * 2.2 + ((y - H / 2) / H) ** 2 * 1.6), 0, 1)
    return Image.fromarray((base * vig[..., None]).clip(0, 255).astype(np.uint8)).convert("RGBA")


def distressed_text(lines, max_w, max_h):
    size = 400
    while True:
        f = ImageFont.truetype(FONT, size)
        boxes = [f.getbbox(t) for t in lines]
        lh = [b[3] - b[1] for b in boxes]; gap = int(size * 0.06)
        tw = max(b[2] - b[0] for b in boxes); th = sum(lh) + gap * (len(lines) - 1)
        if tw <= max_w and th <= max_h: break
        size -= 6
    im = Image.new("L", (tw + 20, th + 20), 0); d = ImageDraw.Draw(im); y = 10
    for t, b, h in zip(lines, boxes, lh):
        d.text((10 - b[0], y - b[1]), t, font=f, fill=255); y += h + gap
    a = np.asarray(im, np.float32) / 255
    speck = rng.random(a.shape) < 0.012
    blot = np.asarray(Image.fromarray((rng.random((a.shape[0] // 3, a.shape[1] // 3)) * 255).astype(np.uint8)).resize(im.size[::-1][::-1], Image.BICUBIC), np.float32) / 255
    a = a * (1 - speck * 0.9) * np.clip(0.78 + blot * 0.4, 0, 1)
    alpha = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    t = Image.new("RGBA", im.size, (232, 230, 224, 0)); t.putalpha(alpha)
    return t


def subject(name, h_frac, x_right, y_off, flip=False, keep=1.0):
    c = Image.open(f"{src}/k/{name}_cut.png").convert("RGBA")
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    c = c.crop(c.getbbox()); c = c.crop((0, 0, c.width, int(c.height * keep)))
    a = c.split()[-1]; rgb = c.convert("RGB")
    if name == 'koch':
        rgb = rgb.filter(ImageFilter.GaussianBlur(1.2)); rgb = ImageEnhance.Contrast(rgb).enhance(1.05)
    else:
        rgb = ImageEnhance.Contrast(rgb).enhance(1.18); rgb = ImageEnhance.Color(rgb).enhance(0.92)
        rgb = rgb.filter(ImageFilter.UnsharpMask(3, 90, 2)); rgb.putalpha(a); c = rgb
    s = H * h_frac / c.height; c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
    al = np.asarray(c.split()[-1], np.float32); hh, ww = al.shape
    yy = np.arange(hh)[:, None]; xx = np.arange(ww)[None, :]
    fade = np.clip((hh - 1 - yy) / (hh * 0.14), 0, 1) * np.clip(xx / (ww * 0.10), 0, 1)
    c.putalpha(Image.fromarray((al * fade).astype(np.uint8)))
    return c, (W - c.width + x_right, H - c.height + y_off)


def arrow(im, tip, length=230, ang=145):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    t = np.deg2rad(ang); tx, ty = tip
    sx, sy = tx - length * np.cos(t), ty - length * np.sin(t)
    pts = [(sx + (tx - sx) * k + 18 * np.sin(k * 3.1) * np.sin(t), sy + (ty - sy) * k - 18 * np.sin(k * 3.1) * np.cos(t)) for k in np.linspace(0, 0.92, 20)]
    d.line(pts, fill=(226, 30, 30, 255), width=16, joint="curve")
    for da in (28, -28):
        a2 = t + np.pi + np.deg2rad(da)
        d.line([(tx, ty), (tx + 70 * np.cos(a2), ty + 70 * np.sin(a2))], fill=(226, 30, 30, 255), width=16)
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(0.8)))


def grain(im):
    a = np.asarray(im.convert("RGB"), np.float32) + rng.normal(0, 6, (H, W, 1))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def make(name, lines, cut, h_frac, x_right, y_off, tip, flip=False, ang=145, tw=940, keep=1.0):
    im = background()
    c, (x, y) = subject(cut, h_frac, x_right, y_off, flip, keep)
    glow = Image.new("RGBA", c.size, (0, 0, 0, 0)); glow.putalpha(c.split()[-1].filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.5)))
    t = distressed_text(lines, tw, 980)
    im.alpha_composite(t, (60, (H - t.height) // 2))
    im.alpha_composite(glow, (x - 20, y)); im.alpha_composite(c, (x, y))
    arrow(im, tip, ang=ang)
    g = grain(im); g.save(f"{out}/{name}_HD.jpg", quality=95, subsampling=0)
    g.resize((1280, 720), Image.LANCZOS).save(f"{out}/{name}.jpg", quality=95, subsampling=0, optimize=True)


make("v2_A_she_was_16", ["SHE WAS", "16."], "k_60", 1.05, 40, 0, (1580, 300))
make("v2_B_just_vitamins", ["JUST", "VITAMINS."], "k_27", 1.0, 60, 0, (1520, 170), tw=880)
make("v2_C_they_killed_heidi", ["THEY", "KILLED", "HEIDI."], "k_510", 1.0, 120, 0, (1440, 170), tw=760)
# user's photo (Dec 2026): East German runner in the GDR vest, bib 120 (photographer: Clarkson Creative; license before use)
make("v3_A_just_vitamins", ["JUST", "VITAMINS."], "koch", 1.45, 40, 0, (1745, 300), tw=900, keep=0.62, ang=120)
make("v3_B_41_years", ["41", "YEARS."], "koch", 1.45, 40, 0, (1745, 300), tw=900, keep=0.62, ang=120)
print("ok")
