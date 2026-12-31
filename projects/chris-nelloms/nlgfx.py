"""Chris Nelloms visual identity: "Two Clocks".
Motif: a stadium race clock with hand-drawn seven-segment digits. Amber = the races (the clock he beat).
Red = the other clock (the case number, the sentence, 2039). Type: Syne (wide modern) for titles,
Fraunces italic for quotes, IBM Plex Mono for labels. Archive 4:3 footage sits in a clean 16:9 frame.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = "/home/user/YouTube-/tools/fonts/"
W, H = 1920, 1080
INK = (8, 9, 11)
AMBER = (255, 168, 38)
AMBER_OFF = (255, 168, 38, 14)
RED = (236, 54, 48)
RED_OFF = (236, 54, 48, 14)
CREAM = (238, 232, 220)
DIM = (150, 146, 138)

_fc = {}
def syne(sz, wght=700):
    k = ("syne", sz, wght)
    if k not in _fc:
        f = ImageFont.truetype(FD + "Syne[wght].ttf", int(sz)); f.set_variation_by_axes([wght]); _fc[k] = f
    return _fc[k]
def quote_font(sz):
    k = ("fr", sz)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + "Fraunces-Italic.ttf", int(sz))
    return _fc[k]
def mono(sz, w="Medium"):
    k = ("pm", sz, w)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + f"IBMPlexMono-{w}.ttf", int(sz))
    return _fc[k]

def tracked(d, xy, text, font, fill, track=0.18, anchor="l"):
    ws = [d.textlength(c, font=font) for c in text]; tw = sum(ws) + track * font.size * (len(text) - 1)
    x, y = xy
    if anchor == "c": x -= tw / 2
    elif anchor == "r": x -= tw
    for c, w in zip(text, ws): d.text((x, y), c, font=font, fill=fill); x += w + track * font.size
    return tw

# ---- seven-segment digits (drawn, not a font) ----
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc",
       "7": "abc", "8": "abcdefg", "9": "abcdfg", "-": "g", " ": "", "A": "abcefg", "E": "adefg", "P": "abefg"}
def _seg_polys(x, y, w, h, t):
    sk = 0.10 * h  # italic skew like a stadium clock
    def P(pts): return [(px + sk * (1 - (py - y) / h), py) for px, py in pts]
    m = y + h / 2; g = t * 0.07
    hz = lambda yy: P([(x + g + t / 2, yy), (x + t + g, yy - t / 2), (x + w - t - g, yy - t / 2), (x + w - g - t / 2, yy),
                       (x + w - t - g, yy + t / 2), (x + t + g, yy + t / 2)])
    vt = lambda xx, y0, y1: P([(xx, y0 + g + t / 2), (xx + t / 2, y0 + t + g), (xx + t / 2, y1 - t - g), (xx, y1 - g - t / 2),
                               (xx - t / 2, y1 - t - g), (xx - t / 2, y0 + t + g)])
    return {"a": hz(y + t / 2), "g": hz(m), "d": hz(y + h - t / 2),
            "f": vt(x + t / 2, y + t / 2, m), "b": vt(x + w - t / 2, y + t / 2, m),
            "e": vt(x + t / 2, m, y + h - t / 2), "c": vt(x + w - t / 2, m, y + h - t / 2)}

def clock(text, h, on=AMBER, off=AMBER_OFF, glow=True, reveal=1.0):
    """Render a seven-segment string ("20.47", "45.59", "2039") to an RGBA image. reveal<1 shows digits cycling."""
    dw, t, gap = h * 0.54, h * 0.14, h * 0.13
    widths = [(h * 0.22 if c in ".:" else dw) for c in text]
    Wd = int(sum(widths) + gap * (len(text) - 1) + h * 0.3); Hd = int(h * 1.2)
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = h * 0.12; y = h * 0.1
    for c, w in zip(text, widths):
        if c in ".:":
            r = t * 0.62
            pts = [(x + w / 2, y + h - r)] if c == "." else [(x + w / 2, y + h * 0.3), (x + w / 2, y + h * 0.72)]
            for px, py in pts: d.ellipse((px - r, py - r, px + r, py + r), fill=on)
        else:
            polys = _seg_polys(x, y, w, h, t)
            lit = SEG.get(c, "")
            for s, poly in polys.items(): d.polygon(poly, fill=on if s in lit else off)
        x += w + gap
    if glow:
        lit_only = Image.new("RGBA", im.size, (0, 0, 0, 0)); lit_only.paste(im, (0, 0), im.getchannel("A").point(lambda v: 255 if v > 200 else 0))
        g = lit_only.filter(ImageFilter.GaussianBlur(h * 0.09))
        out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(g); out.alpha_composite(im)
        return out
    return im

def scrim(img, a=170):
    s = Image.new("RGBA", img.size, INK + (a,)); o = img.convert("RGBA"); o.alpha_composite(s); return o

def vignette(img, k=0.55):
    w, h = img.size; m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).ellipse((-w * 0.2, -h * 0.25, w * 1.2, h * 1.25), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(w * 0.08))
    dark = Image.new("RGBA", (w, h), (0, 0, 0, 255)); dark.putalpha(m.point(lambda v: int((255 - v) * k)))
    o = img.convert("RGBA"); o.alpha_composite(dark); return o

def credit(d, text):
    tracked(d, (W - 40, H - 46), text.upper(), mono(17), DIM + (210,), track=0.08, anchor="r")

def archive_frame(src):
    """4:3 archive frame centered in 16:9 with a blurred, darkened fill and a thin amber rule."""
    s = src.convert("RGB")
    bg = s.resize((W, int(W * s.height / s.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = scrim(bg, 190)
    fh = H; fw = int(fh * 4 / 3)
    fg = s.resize((fw, fh), Image.LANCZOS)
    bg.paste(fg, ((W - fw) // 2, 0))
    d = ImageDraw.Draw(bg)
    for xx in ((W - fw) // 2 - 2, (W + fw) // 2 + 1): d.line([(xx, 0), (xx, H)], fill=AMBER + (90,), width=2)
    return bg

def chapter_card(bg, time_text, label, sub, color="amber"):
    on, off = (AMBER, AMBER_OFF) if color == "amber" else (RED, RED_OFF)
    im = vignette(scrim(bg.convert("RGB").filter(ImageFilter.GaussianBlur(14)), 215), 0.6)
    c = clock(time_text, 250, on, off)
    im.alpha_composite(c, ((W - c.width) // 2, 300))
    d = ImageDraw.Draw(im)
    tracked(d, (W // 2, 640), label.upper(), mono(26, "SemiBold"), on + (255,), track=0.3, anchor="c")
    f = syne(64, 700); tw = d.textlength(sub, font=f)
    d.text(((W - tw) / 2, 700), sub, font=f, fill=CREAM)
    return im

def quote_card(bg, text, who, color=AMBER):
    im = vignette(scrim(bg, 185), 0.5); d = ImageDraw.Draw(im)
    f = quote_font(66); words = text.split(); lines = []; cur = ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) < 1350: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur)
    y = H / 2 - len(lines) * 44
    d.line([(285, y + 8), (285, y + len(lines) * 88 - 10)], fill=color + (255,), width=5)
    for ln in lines: d.text((320, y), ln, font=f, fill=CREAM); y += 88
    tracked(d, (322, y + 28), who.upper(), mono(24, "SemiBold"), color + (255,), track=0.2)
    return im

def name_tag(im, name, line2, x=96, y=860):
    d = ImageDraw.Draw(im, "RGBA")
    f = syne(54, 800); tw = d.textlength(name, font=f)
    l2 = sum(d.textlength(c, font=mono(22)) for c in line2) + 0.16 * 22 * len(line2)
    d.rectangle((x - 22, y - 14, x + max(tw, l2) + 28, y + 128), fill=INK + (200,))
    d.rectangle((x - 22, y - 14, x - 14, y + 128), fill=AMBER + (255,))
    d.text((x, y), name, font=f, fill=CREAM)
    tracked(d, (x + 2, y + 80), line2.upper(), mono(22, "Medium"), AMBER + (255,), track=0.16)
    return im
