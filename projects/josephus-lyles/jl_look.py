"""Josephus Lyles visual identity: "The Next Lane Over".
Motif: two neighbouring track lanes. Noah's lane is lit (sodium amber), Josephus's lane sits in shadow (slate blue).
Every label lives between two chalk lane lines; chapter cards are a pair of lanes running into the dark.
Type: Fraunces SemiBold (display), Fraunces Italic (quotes), Archivo Narrow Medium (data/labels, sentence case).
Palette: night charcoal, chalk, sodium amber (Noah / light), slate (Josephus / shadow)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
NIGHT = (16, 16, 19); CHALK = (238, 234, 224); AMBER = (232, 163, 61); SLATE = (122, 142, 170); DIM = (128, 128, 134)
W, H = 1920, 1080

def disp(sz): return ImageFont.truetype(F + "Fraunces-SemiBold.ttf", sz)
def ital(sz): return ImageFont.truetype(F + "Fraunces-Italic.ttf", sz)
def lab(sz): return ImageFont.truetype(F + "ArchivoNarrow-Medium.ttf", sz)

def grade(im):
    """clean modern grade: gentle contrast, slightly cool shadows, neutral highs"""
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.10 + 0.5, 0, 1)
    l = a.mean(2, keepdims=True); sh = (1 - l) ** 2
    a = a + sh * np.array([-0.02, -0.005, 0.03])
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

def shade(im, side="bottom", s=0.75, frac=0.45):
    """soft gradient for legibility"""
    w, h = im.size; a = np.asarray(im.convert("RGB")).astype(np.float32)
    if side == "bottom":
        g = np.clip((np.arange(h) - h * (1 - frac)) / (h * frac), 0, 1)[:, None, None]
    elif side == "left":
        g = np.clip(1 - np.arange(w) / (w * frac), 0, 1)[None, :, None]
    else:
        g = np.ones((1, 1, 1))
    a = a * (1 - s * g ** 1.3)
    return Image.fromarray(a.astype(np.uint8))

def lanes(d, x, y, h, gap, col=CHALK, lw=3):
    d.line([x, y, x, y + h], fill=col, width=lw); d.line([x + gap, y, x + gap, y + h], fill=col, width=lw)

def lower_third(im, name, role, lane_no="5", col=SLATE):
    """name between two lane lines, lane number tag above the inner line"""
    im = im.copy(); d = ImageDraw.Draw(im, "RGBA")
    f1, f2 = disp(60), lab(30)
    tw = max(d.textlength(name, font=f1), d.textlength(role, font=f2)) + 70
    x, y = 120, H - 250
    d.rectangle([x, y, x + tw, y + 150], fill=(16, 16, 19, 120))
    lanes(d, x, y - 20, 190, tw)
    d.rectangle([x - 16, y - 66, x + 16, y - 26], fill=col); d.text((x, y - 46), lane_no, font=lab(28), fill=NIGHT, anchor="mm")
    d.text((x + 35, y + 22), name, font=f1, fill=CHALK)
    d.text((x + 35, y + 100), role, font=f2, fill=col)
    return im

def chapter_card(num, title, year):
    """two lanes in perspective running into the dark; Noah's lit, Josephus's in shadow"""
    im = Image.new("RGB", (W, H), NIGHT); d = ImageDraw.Draw(im, "RGBA")
    vx, vy = W * 0.5, H * 0.30
    xs = [W * 0.18, W * 0.50, W * 0.82]
    # lane fills
    poly_l = [(xs[0], H), (xs[1], H), (vx, vy), (vx - 2, vy)]
    poly_r = [(xs[1], H), (xs[2], H), (vx + 2, vy), (vx, vy)]
    glow = Image.new("RGB", (W, H), (0, 0, 0)); g = ImageDraw.Draw(glow)
    g.polygon(poly_l, fill=(70, 46, 16)); glow = glow.filter(ImageFilter.GaussianBlur(40))
    im = Image.fromarray(np.clip(np.asarray(im).astype(np.int16) + np.asarray(glow), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
    d.polygon(poly_r, fill=(26, 30, 38))
    for x0 in xs:
        d.line([x0, H, vx, vy], fill=(238, 234, 224, 150), width=4)
    # fade to dark toward the vanishing point
    a = np.asarray(im).astype(np.float32); yy = np.arange(H)[:, None, None]
    m = np.clip((yy - vy) / (H - vy), 0, 1) ** 0.8
    a = NIGHT + (a - NIGHT) * m
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
    d.text((W / 2, 170), f"Part {num}", font=lab(34), fill=AMBER, anchor="mm")
    d.text((W / 2, 260), title, font=disp(96), fill=CHALK, anchor="mm")
    d.text((W / 2, 345), year, font=ital(44), fill=DIM, anchor="mm")
    return im

def compare(bg, rows, title="Same age, next lane over"):
    """two lanes side by side: Noah (lit) | Josephus (shadow), one row per year"""
    im = shade(bg.convert("RGB").filter(ImageFilter.GaussianBlur(8)), "none", 0.78); d = ImageDraw.Draw(im, "RGBA")
    cx = W / 2; lw = 600; top = 260; rh = 140; gp = 80
    d.text((cx, 120), title, font=ital(56), fill=CHALK, anchor="mm")
    # lane boxes
    d.rectangle([cx - lw - gp, top - 90, cx - gp, top + rh * len(rows)], fill=(232, 163, 61, 40))
    d.rectangle([cx + gp, top - 90, cx + lw + gp, top + rh * len(rows)], fill=(122, 142, 170, 30))
    for x in (cx - lw - gp, cx - gp, cx + gp, cx + lw + gp):
        d.line([x, top - 90, x, top + rh * len(rows)], fill=(238, 234, 224, 170), width=3)
    d.text((cx - gp - lw / 2, top - 45), "Noah", font=disp(50), fill=AMBER, anchor="mm")
    d.text((cx + gp + lw / 2, top - 45), "Josephus", font=disp(50), fill=SLATE, anchor="mm")
    for i, (yr, a, b) in enumerate(rows):
        y = top + 20 + i * rh
        d.text((cx, y + 40), yr, font=lab(32), fill=DIM, anchor="mm")
        d.text((cx - gp - 30, y + 40), a, font=lab(40), fill=CHALK, anchor="rm")
        d.text((cx + gp + 30, y + 40), b, font=lab(40), fill=(205, 210, 220), anchor="lm")
    return im

def quote(bg, text, who, side="left"):
    """Fraunces italic quote, amber lane line on its left"""
    b = bg.convert("RGB"); bl = shade(b.filter(ImageFilter.GaussianBlur(10)), "none", 0.55)
    m = Image.fromarray((np.clip(1 - np.arange(W) / (W * 0.62), 0, 1) ** 0.7 * 255).astype(np.uint8)[None, :].repeat(H, 0))
    im = shade(Image.composite(bl, b, m), "left", 0.6, 0.7); d = ImageDraw.Draw(im, "RGBA")
    f = ital(62); words = text.split(); lines = []; cur = ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) > 860: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    y0 = H / 2 - len(lines) * 40 - 30
    d.line([130, y0 - 10, 130, y0 + len(lines) * 80 + 70], fill=AMBER, width=4)
    for i, l in enumerate(lines): d.text((170, y0 + i * 80), l, font=f, fill=CHALK)
    d.text((170, y0 + len(lines) * 80 + 30), who, font=lab(32), fill=AMBER)
    return im

def year_tag(im, year, place):
    """top-left data label between lane lines"""
    im = im.copy(); d = ImageDraw.Draw(im, "RGBA"); f = lab(34)
    t = f"{year}   {place}"; tw = d.textlength(t, font=f) + 44
    lanes(d, 90, 70, 64, tw, (238, 234, 224, 200), 2)
    d.text((112, 102), t, font=f, fill=CHALK, anchor="lm")
    return im
