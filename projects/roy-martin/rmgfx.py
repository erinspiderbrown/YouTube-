"""Roy Martin visual identity: "The Baton".
Motif: the 200m high school record is a baton passed down a relay lane: Roy Martin (1985) -> Noah Lyles (2016)
-> Tate Taylor (2026). A copper baton capsule + a thin vertical lane line carry every graphic; names sit on the lane
like runners at the exchange zone. Night navy + copper + bone, no glass boxes, no pills.
Type: Instrument Serif (names, numbers, quotes: editorial, modern), Martian Mono (small data labels, sentence case).
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = "/home/user/YouTube-/tools/fonts/"
W, H = 1920, 1080
NAVY = (10, 16, 30)
COPPER = (214, 128, 64)
COPPER_D = (150, 82, 40)
BONE = (238, 231, 219)
STEEL = (128, 138, 154)

_fc = {}
def serif(sz, italic=False):
    k = ("is", sz, italic)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + ("InstrumentSerif-Italic.ttf" if italic else "InstrumentSerif-Regular.ttf"), int(sz))
    return _fc[k]
def mono(sz, wght=560, wdth=100):
    k = ("mm", sz, wght, wdth)
    if k not in _fc:
        f = ImageFont.truetype(FD + "MartianMono[wdth,wght].ttf", int(sz))
        try: f.set_variation_by_axes([wght, wdth])
        except Exception: pass
        _fc[k] = f
    return _fc[k]

def ss(sz):  # supersample helper
    return Image.new("RGBA", (sz[0] * 2, sz[1] * 2), (0, 0, 0, 0))

def baton(d, x, y, w, h, fill=COPPER, prog=1.0):
    """Copper baton capsule (rounded bar with a darker grip band)."""
    w = max(h, w * prog)
    d.rounded_rectangle((x, y, x + w, y + h), radius=h / 2, fill=fill)
    if w > h * 3:
        gx = x + w * 0.62
        d.rectangle((gx, y, gx + h * 0.5, y + h), fill=COPPER_D)

def shade(img, a=0.55, side="l"):
    """Soft navy gradient from one side so type sits on footage without a box."""
    g = Image.new("L", (W, 1)); px = g.load()
    for i in range(W):
        t = i / W if side == "r" else 1 - i / W
        px[i, 0] = int(255 * a * max(0, min(1, (t - 0.25) / 0.6)) ** 1.4)
    g = g.resize((W, H)); ov = Image.new("RGB", (W, H), NAVY)
    return Image.composite(ov, img.convert("RGB"), g)

def grade(img, bw=False, crop=None):
    img = img.convert("RGB")
    if crop:  # crop box in source pixels, then fill 16:9 (scale to cover)
        img = img.crop(crop); s = max(W / img.width, H / img.height)
        img = img.resize((int(img.width * s + .5), int(img.height * s + .5)), Image.LANCZOS)
        l, tp = (img.width - W) // 2, (img.height - H) // 2; img = img.crop((l, tp, l + W, tp + H))
    img = img.resize((W, H))
    img = ImageEnhance.Contrast(img).enhance(1.12)
    if bw: img = ImageEnhance.Color(img).enhance(0.0)
    else: img = ImageEnhance.Color(img).enhance(0.85)
    return img

def ledger(rows, prog=1.0, title="National high school record · 200m"):
    """rows: [(year, name, time, note, hot)], drawn on a relay lane. Returns RGBA 1920x1080."""
    im = ss((W, H)); d = ImageDraw.Draw(im); S = 2
    x0, y0, gap = 1060 * S, 250 * S, 220 * S
    d.text((x0, y0 - 110 * S), title, font=serif(46 * S, True), fill=BONE)
    lane_end = y0 + gap * (len(rows) - 1) * min(1, prog * 1.2)
    d.line((x0, y0 + 30 * S, x0, lane_end + 30 * S), fill=STEEL + (160,), width=2 * S)
    for i, (yr, name, tm, note, hot) in enumerate(rows):
        a = max(0.0, min(1.0, prog * len(rows) - i))
        if a <= 0: continue
        y = y0 + i * gap; al = int(255 * a)
        col = BONE if hot else (BONE[0], BONE[1], BONE[2])
        dim = 255 if hot else 150
        r = 11 * S
        d.ellipse((x0 - r, y + 30 * S - r, x0 + r, y + 30 * S + r), fill=(COPPER if hot else STEEL) + (al,))
        d.text((x0 + 44 * S, y - 6 * S), yr, font=mono(24 * S), fill=STEEL + (al,))
        d.text((x0 + 44 * S, y + 22 * S), name, font=serif(84 * S), fill=col + (int(al * dim / 255),))
        nw = d.textlength(name, font=serif(84 * S))
        d.text((x0 + 44 * S + nw + 34 * S, y + 22 * S), tm, font=serif(84 * S, True), fill=(COPPER if hot else STEEL) + (al,))
        if note: d.text((x0 + 44 * S, y + 124 * S), note, font=mono(22 * S), fill=(COPPER if hot else STEEL) + (al,))
        if hot: baton(d, x0 + 44 * S, y + 112 * S - 30 * S, 0, 0) if False else None
    return im.resize((W, H), Image.LANCZOS)

def lower_third(name, desc, prog=1.0, x=110, y=860):
    im = ss((W, H)); d = ImageDraw.Draw(im); S = 2
    baton(d, x * S, (y - 26) * S, 150 * S, 12 * S, prog=prog)
    a = int(255 * min(1, prog * 1.5))
    d.text((x * S, (y - 2) * S), name, font=serif(72 * S), fill=BONE + (a,))
    d.text((x * S + 2 * S, (y + 84) * S), desc, font=mono(22 * S), fill=(220, 214, 204, a))
    return im.resize((W, H), Image.LANCZOS)

def quote(text, who, width=1100, x=150, y=330, prog=1.0):
    im = ss((W, H)); d = ImageDraw.Draw(im); S = 2; f = serif(76 * S, True)
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) > width * S and cur: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    baton(d, x * S, (y - 50) * S, 110 * S, 12 * S, prog=prog)
    n = max(1, int(round(len(lines) * min(1, prog * 1.3))))
    for i, l in enumerate(lines[:n]): d.text((x * S, (y + i * 92) * S), l, font=f, fill=BONE)
    d.text((x * S, (y + len(lines) * 92 + 30) * S), who, font=mono(24 * S), fill=COPPER)
    return im.resize((W, H), Image.LANCZOS)
