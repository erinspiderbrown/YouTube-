"""TARNISH: visual identity for the Gabby Thomas "fall off" video (6 Dec 2026).

Built from the story: three gold medals that look worse every season. The gold itself is the motif.
  - type: Instrument Serif (headlines, names, big times; italic for quotes and chapter numerals) + Space Grotesk
    (labels, subtitles, post text). No Inter/Anton/Bebas, no pills, no glass boxes, no yellow highlight numbers.
  - palette: ink black, ivory, gilt (antique gold leaf, a vertical metal gradient, never flat yellow) and tarnish
    (oxidised grey-green). Gilt = the gold era / Eugene / her claims; tarnish = the fall.
  - motifs: words are "foil-pressed" in (a soft diagonal reveal with a sheen that sweeps across the gilt); TARNISH
    creeps across gilt figures from the left in mottled patches when a number goes bad; a thin double medal-ring
    draws itself behind big numbers and chapter numerals; plaque-style results with dot leaders; her posts are
    recreated as ivory paper cards with a gilt edge.
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern).
"""
import math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
IS_, ISI_, SG_ = f"{FD}/InstrumentSerif-Regular.ttf", f"{FD}/InstrumentSerif-Italic.ttf", f"{FD}/SpaceGrotesk[wght].ttf"
INK = (14, 11, 10); IVORY = (238, 231, 215); DIM = (150, 144, 132); OX = (150, 38, 34)
GT, GM, GB = (236, 212, 160), (186, 150, 90), (112, 82, 42)        # gilt: top / mid / bottom
TT, TB = (178, 190, 174), (98, 112, 102)                              # tarnish
GFLAT = (200, 166, 104)


@lru_cache(256)
def _font(path, size, w=None):
    f = ImageFont.truetype(path, int(size))
    if w is not None:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f


def SER(s): return _font(IS_, s)
def ITA(s): return _font(ISI_, s)
def SG(s, w=500): return _font(SG_, s, w)


def tw(txt, f, tr=0): return sum(f.getlength(c) for c in txt) + tr * max(0, len(txt) - 1)


def tdraw(d, x, y, txt, f, fill, tr=0, anchor="l"):
    w = tw(txt, f, tr)
    if anchor == "c": x -= w / 2
    elif anchor == "r": x -= w
    for c in txt: d.text((x, y), c, font=f, fill=fill, anchor="ls"); x += f.getlength(c) + tr
    return w


def fade(im, k):
    if k >= 1: return im
    o = im.copy(); o.putalpha(im.split()[3].point(lambda v: int(v * max(0, k)))); return o


def shade(im, r=14, a=0.55):
    al = im.split()[3]; out = layer()
    dk = Image.new("RGBA", im.size, (0, 0, 0, 0)); dk.putalpha(al.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a)))
    out.alpha_composite(dk, (0, 5)); out.alpha_composite(im); return out


def scrim(a, where="full"):
    im = layer()
    if a <= 0: return im
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = INK
    if where == "full":
        y = np.arange(H, dtype=np.float32)[:, None]; x = np.arange(W, dtype=np.float32)[None, :]
        v = 0.82 + 0.18 * np.clip(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2, 0, 1)   # soft vignette
        g[..., 3] = np.clip(255 * a * v, 0, 255).astype(np.uint8)
    elif where == "bottom":
        y = np.arange(H, dtype=np.float32); ramp = np.clip((y - H * 0.40) / (H * 0.60), 0, 1) ** 1.25
        g[..., 3] = (255 * a * ramp)[:, None].astype(np.uint8)
    elif where == "left":
        x = np.arange(W, dtype=np.float32); ramp = np.clip(1 - x / (W * 0.62), 0, 1) ** 1.2
        g[..., 3] = (255 * a * ramp)[None, :].astype(np.uint8)
    return Image.fromarray(g, "RGBA")


def _lerp(a, b, t): return np.asarray(a, np.float32) + (np.asarray(b, np.float32) - np.asarray(a, np.float32)) * t


@lru_cache(32)
def _noise(h, w, seed):
    rng = np.random.default_rng(seed)
    lo = Image.fromarray((rng.random((max(2, h // 26 + 2), max(2, w // 26 + 2))) * 255).astype(np.uint8), "L")
    a = np.asarray(lo.resize((w, h), Image.BICUBIC), np.float32) / 255
    fine = np.asarray(Image.fromarray((rng.random((max(2, h // 7 + 2), max(2, w // 7 + 2))) * 255).astype(np.uint8), "L").resize((w, h), Image.BICUBIC), np.float32) / 255
    return 0.75 * a + 0.25 * fine


def paint(mask, tone="gilt", sheen=None, tarn=0.0, seed=3, alpha=1.0):
    """Colour an L mask: gilt metal gradient (+ moving sheen band), ivory, or tarnish creeping in from the left."""
    bb = mask.getbbox(); out = np.zeros((H, W, 4), np.float32)
    if not bb: return layer()
    x0, y0, x1, y1 = bb; m = np.asarray(mask, np.float32)[y0:y1, x0:x1] / 255; h, w = m.shape
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; xx = np.linspace(0, 1, w, dtype=np.float32)[None, :, None]
    if tone == "ivory": col = np.broadcast_to(np.asarray(IVORY, np.float32), (h, w, 3)).copy()
    elif tone == "dim": col = np.broadcast_to(np.asarray(DIM, np.float32), (h, w, 3)).copy()
    else:
        col = np.where(yy < 0.5, _lerp(GT, GM, yy * 2), _lerp(GM, GB, (yy - 0.5) * 2))
        col = col * (1 + 0.05 * np.sin(xx * 9 + yy * 4))
        col = np.broadcast_to(col, (h, w, 3)).copy()
        if sheen is not None and 0 < sheen < 1:
            c = -0.35 + 1.75 * sheen; band = np.exp(-(((xx + 0.35 * yy) - c) / 0.07) ** 2)
            col = col + 95 * band
        if tone == "tarnish": tarn = max(tarn, 1.0)
        if tarn > 0:
            nz = _noise(h, w, seed)[..., None]; th = 0.55 * xx + 0.45 * nz
            k = np.clip((tarn * 1.25 - th) / 0.14, 0, 1)
            tc = _lerp(TT, TB, yy) * (0.86 + 0.28 * nz)
            col = col * (1 - k) + tc * k
    out[y0:y1, x0:x1, :3] = np.clip(col, 0, 255); out[y0:y1, x0:x1, 3] = m * 255 * alpha
    return Image.fromarray(out.astype(np.uint8), "RGBA")


def foil(mask, k, soft=0.22):
    """Foil-press reveal of an L mask: a soft diagonal front travels left to right."""
    if k >= 1: return mask
    if k <= 0: return Image.new("L", mask.size, 0)
    bb = mask.getbbox()
    if not bb: return mask
    x0, y0, x1, y1 = bb; a = np.asarray(mask, np.float32).copy(); h, w = y1 - y0, x1 - x0
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]; xx = np.linspace(0, 1, w, dtype=np.float32)[None, :]
    p = 0.86 * xx + 0.14 * yy; f = np.clip((ease(k) * (1 + soft) - p) / soft, 0, 1)
    a[y0:y1, x0:x1] *= f; a[:y0] = a[:y0] * 0; a[y1:] = 0
    return Image.fromarray(a.astype(np.uint8), "L")


def tmask(xy, txt, f, anchor="ls", tr=0):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    if tr:
        x, y = xy; ww = tw(txt, f, tr)
        if anchor[0] == "m": x -= ww / 2
        elif anchor[0] == "r": x -= ww
        for c in txt: d.text((x, y), c, font=f, fill=255, anchor="ls"); x += f.getlength(c) + tr
    else: d.text(xy, txt, font=f, fill=255, anchor=anchor)
    return m


def gold_text(xy, txt, f, k, tone="gilt", anchor="ls", sheen_at=None, tarn=0.0, tr=0, seed=3):
    m = foil(tmask(xy, txt, f, anchor, tr), k)
    sh = sheen_at if sheen_at is not None else (k * 1.15 - 0.1)
    return paint(m, tone, sh if tone in ("gilt", "tarnish") else None, tarn, seed)


def ring(d, cx, cy, r, g, a=1.0, col=GFLAT, gap=11):
    """Thin double medal ring drawing itself clockwise from 12 o'clock."""
    if g <= 0 or a <= 0: return
    e = -90 + 360 * g
    for rr, wd, al in ((r, 2, 1.0), (r - gap, 1, 0.55)):
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], -90, e, fill=col + (int(255 * a * al),), width=wd)
    if g < 1:
        x = cx + r * math.cos(math.radians(e)); y = cy + r * math.sin(math.radians(e))
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=GT + (int(255 * a),))


def rule(d, x0, x1, y, a, col=GFLAT, ends=True):
    if x1 <= x0 or a <= 0: return
    d.line([(x0, y), (x1, y)], fill=col + (int(200 * a),), width=1)
    if ends:
        for x in (x0, x1): d.ellipse([x - 5, y - 5, x + 5, y + 5], outline=col + (int(230 * a),), width=1)


def _roll(final, k):
    digs = [c for c in final if c.isdigit()]
    if not digs or k >= 1: return final
    val = int("".join(digs)); cur = str(int(val * k)).zfill(len(digs)); it = iter(cur)
    return "".join(next(it) if c.isdigit() else c for c in final)


ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII"}


def _wrap(words, f, maxw):
    lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > maxw: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    return lines


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=44):
    """Interview subtitles: Space Grotesk, spoken word ivory, the rest dim; a short gilt bar under the spoken word."""
    f = SG(size, 500); maxw = W - 520; lines, cur = [], []
    for w in words:
        if cur and f.getlength(" ".join(x[0] for x in cur + [w])) > maxw: lines.append(cur); cur = []
        cur.append(w)
    if cur: lines.append(cur)
    pages = [lines[i:i + 2] for i in range(0, len(lines), 2)]; curp = None
    for pg in pages:
        if t >= pg[0][0][1] - 0.15: curp = pg
    if not curp: return layer()
    a = curp[0][0][1]; b = curp[-1][-1][2]; nxt = [p for p in pages if p[0][0][1] > a]; end = (nxt[0][0][0][1] - 0.05) if nxt else b + 0.7
    k = ease(seg(t, a - 0.15, a + 0.12)) * (1 - ease(seg(t, end - 0.15, end + 0.1)))
    if k <= 0: return layer()
    im = layer(); d = ImageDraw.Draw(im); lh = size * 1.34; y0 = H - 100 - (len(curp) - 1) * lh
    for li, ln in enumerate(curp):
        x = W / 2 - f.getlength(" ".join(w[0] for w in ln)) / 2
        for w, w0, w1 in ln:
            on = ease(seg(t, w0 - 0.04, w0 + 0.1))
            c = tuple(int(DIM[i] + (IVORY[i] - DIM[i]) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w0 + 0.08)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.3)))
            if u > 0: d.line([(x, y0 + li * lh + 12), (x + f.getlength(w), y0 + li * lh + 12)], fill=GFLAT + (int(200 * k * u),), width=2)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.4, W, H], fill=(0, 0, 0, int(115 * k)))
    band = band.filter(ImageFilter.GaussianBlur(34)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Name card, upper left: small caps line, gilt serif name foil-pressed in, ringed rule, ivory role."""
    L = min(dur, 5.0); k = 1 - inout(seg(t, L - 0.45, L))
    if k <= 0: return layer()
    im = layer(); d = ImageDraw.Draw(im); x, y = 130, 230
    fN = SER(96); wN = fN.getlength(nm)
    if where: tdraw(d, x, y - 100, where.upper(), SG(18, 500), DIM + (int(255 * ease(seg(t, 0.3, 0.8))),), 4)
    im.alpha_composite(gold_text((x - 2, y), nm, fN, seg(t, 0.0, 0.8)))
    rule(d, x, x + max(wN, 420) * ease(seg(t, 0.25, 1.0)), y + 26, 1, ends=False)
    d.ellipse([x - 5, y + 21, x + 5, y + 31], outline=GFLAT + (230,), width=1)
    if role: tdraw(d, x, y + 72, role, SG(26, 500), IVORY + (int(235 * ease(seg(t, 0.45, 0.9))),), 1)
    return fade(shade(im, 16, 0.65), k)


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl", code=None):
    """Lower headline: gilt small-caps kicker, big ivory serif headline foil-pressed in, gilt rule."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.66 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 130, H - 170
    f = SER(136)
    while f.getlength(headline) > W - 260: f = SER(f.size - 6)
    hw = f.getlength(headline)
    tdraw(d, x, y - f.size * 0.86 - 22, kicker.upper(), SG(24, 600), GFLAT + (int(255 * ease(seg(t, 0.1, 0.5))),), 4)
    im.alpha_composite(paint(foil(tmask((x - 4, y), headline, f), seg(t, 0.1, 0.95)), "ivory"))
    rule(d, x, x + max(hw, 620) * ease(seg(t, 0.3, 1.1)), y + 34, 0.9)
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def number(t, dur, value, label, sub="", scale=None, tone="gilt"):
    """A big time inside a medal ring. tone='gilt' (the gold era) or 'fall' (gilt that tarnishes while you look at it)
    or 'tarnish' (already gone)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.84 * k)
    f = SER(330)
    while f.getlength(value) > W - 420: f = SER(f.size - 10)
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2 + 70
    ring(d, W / 2, cy - f.size * 0.33, 360, ease(seg(t, 0.0, 1.1)), 0.9 if tone == "gilt" else 0.6, GFLAT if tone == "gilt" else TT)
    tn = ease(seg(t, 1.0, 2.4)) if tone == "fall" else 0.0
    im.alpha_composite(gold_text((W / 2, cy), _roll(value, ease(seg(t, 0.05, 0.85))), f, seg(t, 0.0, 0.8),
                                 "tarnish" if tone == "tarnish" else "gilt", "ms", tarn=tn, seed=len(value)))
    ly = cy + 110
    tdraw(d, W / 2, ly, label.upper(), SG(30, 600), IVORY + (int(255 * ease(seg(t, 0.4, 0.9))),), 5, "c")
    if sub: tdraw(d, W / 2, ly + 46, sub, SG(24, 400), DIM + (int(240 * ease(seg(t, 0.9, 1.4))),), 1, "c")
    out.alpha_composite(fade(shade(im, 18), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate: ink, a medal ring draws itself around an italic gilt numeral, ivory serif title beneath."""
    k = life(t, dur, 0.4, 0.5); out = scrim(0.93 * k); fo = 1 - inout(seg(t, dur - 0.5, dur))
    try: rn = ROMAN.get(int(num), str(num))
    except ValueError: rn = str(num)
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2 - 120
    ring(d, W / 2, cy, 120, ease(seg(t, 0.05, 1.0)), 0.95)
    im.alpha_composite(gold_text((W / 2, cy + 44), rn, ITA(130), seg(t, 0.25, 0.9), anchor="ms", sheen_at=seg(t, 0.6, 1.8)))
    fT = SER(128)
    while fT.getlength(ttl) > 1500: fT = SER(fT.size - 6)
    im.alpha_composite(paint(foil(tmask((W / 2, H / 2 + 150), ttl, fT, "ms"), seg(t, 0.45, 1.3)), "ivory"))
    g = ease(seg(t, 0.7, 1.5)); tw_ = fT.getlength(ttl) / 2 + 60
    rule(d, W / 2 - tw_ * g, W / 2 + tw_ * g, H / 2 + 196, g * 0.9)
    out.alpha_composite(fade(shade(im, 18, 0.5), fo)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.55 * k); im = layer(); d = ImageDraw.Draw(im)
    f = SER(124)
    im.alpha_composite(paint(foil(tmask((W / 2, H / 2 + 40), text, f, "ms"), seg(t, 0.05, 0.85)), "ivory"))
    if sub: tdraw(d, W / 2, H / 2 + 112, sub.upper(), SG(24, 600), GFLAT + (int(240 * ease(seg(t, 0.5, 1.0))),), 4, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=120, last="gilt"):
    """Statement: ivory serif lines foil-pressed one by one; the last line italic in gilt (or tarnish / 'fall')."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.74 * k)
    fR = SER(size); fI = ITA(size)
    for ln in lines:
        while max(fR.getlength(ln), fI.getlength(ln)) > W - 260: fR = SER(fR.size - 6); fI = ITA(fR.size)
    im = layer(); d = ImageDraw.Draw(im); lh = fR.size * 1.08; y = H / 2 - (len(lines) - 1) * lh / 2 + fR.size * 0.3
    if kicker: tdraw(d, W / 2, y - fR.size - 10, kicker.upper(), SG(24, 600), DIM + (240,), 5, "c")
    for i, ln in enumerate(lines):
        kk = seg(t, 0.1 + 0.45 * i, 0.85 + 0.45 * i)
        if i == len(lines) - 1 and len(lines) > 1:
            tn = ease(seg(t, 1.2 + 0.45 * i, 2.6 + 0.45 * i)) if last == "fall" else 0
            im.alpha_composite(gold_text((W / 2, y + i * lh), ln, fI, kk, "tarnish" if last == "tarnish" else "gilt", "ms", tarn=tn))
        else: im.alpha_composite(paint(foil(tmask((W / 2, y + i * lh), ln, fR, "ms"), kk), "ivory"))
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who=""):
    """On-screen quote: a big gilt opening mark, italic ivory serif words settling in, small-caps attribution."""
    out = scrim(0.74 * life(t, dur, 0.5, 0.45)); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = ITA(76); words = text.split(); lines = _wrap(words, f, 1280)
    lh = 92; bh = len(lines) * lh; x0 = 320; y0 = H / 2 - bh / 2 + 56
    im = layer(); d = ImageDraw.Draw(im)
    im.alpha_composite(gold_text((x0 - 150, y0 + 70), "“", SER(300), seg(t, 0, 0.6), sheen_at=seg(t, 0.3, 1.5)))
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); i = 0
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            a = ease(seg(t, 0.25 + i * per, 0.25 + i * per + 0.4)); dy = (1 - a) * 10
            d.text((x, y0 + li * lh + dy), wd, font=f, fill=IVORY + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.25 + n * per, 0.85 + n * per)); yy = y0 + bh + 18
        rule(d, x0, x0 + 60 * a, yy - 8, a, ends=False)
        tdraw(d, x0 + 80, yy, who.upper(), SG(22, 600), GFLAT + (int(255 * a),), 3)
    out.alpha_composite(fade(shade(im, 18, 0.6), fo)); return out


def _paper(w, h, seed=0):
    rng = np.random.default_rng(seed)
    col = np.array(IVORY, np.float32)[None, None, :] + rng.normal(0, 1.6, (h, w, 1))
    a = np.full((h, w, 1), 255, np.float32)
    im = Image.fromarray(np.concatenate([col, a], -1).clip(0, 255).astype(np.uint8), "RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 16, fill=255); im.putalpha(m)
    return im


_EMO = {}
def _isemo(w): return any(ord(c) > 0x2500 for c in w)
def emoji_img(w, size):
    """Colour emoji word (Noto Color Emoji only renders at 109 px): draw at 109, scale to `size`."""
    key = (w, size)
    if key not in _EMO:
        f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
        ch = [c for c in w if ord(c) > 0x2500 and c not in "\ufe0f\u200d"]
        im = Image.new("RGBA", (int(136 * len(ch)) + 10, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i, c in enumerate(ch): d.text((i * 136, 0), c, font=f, embedded_color=True)
        im = im.crop(im.getbbox() or (0, 0, 1, 1)); r = size / 109
        _EMO[key] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _EMO[key]

def post(t, dur, who, handle, text, when="", mark=None, note=""):
    """Her post, recreated: ivory paper card, gilt left edge, avatar initial in a medal ring, Space Grotesk text.
    mark = a phrase inside text to underline in gilt as it is read; note = small caps line under the card."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.62 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = SG(42, 450); words = text.split(); lines = _wrap(words, f, 1000)
    pw = 1180; lh = 58; ph = 190 + len(lines) * lh + (56 if when else 20)
    pl = _paper(pw, ph, len(text) % 7); d = ImageDraw.Draw(pl)
    d.rectangle([0, 18, 5, ph - 18], fill=GM + (255,))
    ring(d, 92, 92, 42, 1.0, 1.0, GB, 7); d.text((92, 108), (who[:1] or "?").upper(), font=SER(52), fill=GB + (255,), anchor="ms")
    d.text((156, 86), who, font=SG(34, 700), fill=INK + (255,), anchor="ls")
    d.text((156, 124), handle, font=SG(26, 400), fill=(118, 112, 102, 255), anchor="ls")
    n = len(words); per = min(0.14, max(0.05, dur * 0.45 / max(1, n))); i = 0; y = 196
    mw = mark.split() if mark else []; ms = -1
    if mw:
        for j in range(n - len(mw) + 1):
            if [w.strip(",.!?…") .lower() for w in words[j:j + len(mw)]] == [w.strip(",.!?…").lower() for w in mw]: ms = j; break
    for li, ln in enumerate(lines):
        x = 60
        for wd in ln:
            a = ease(seg(t, 0.35 + i * per, 0.35 + i * per + 0.3)); ww = f.getlength(wd)
            if ms >= 0 and ms <= i < ms + len(mw):
                u = ease(seg(t, 0.6 + (ms + len(mw)) * per, 1.1 + (ms + len(mw)) * per))
                if u > 0: d.rectangle([x - 4, y + li * lh + 8, x + (ww + f.getlength(" ") if i < ms + len(mw) - 1 else ww) * u + 2, y + li * lh + 14], fill=GM + (int(230 * u),))
            if _isemo(wd):
                em = emoji_img(wd, 40); pl.alpha_composite(fade(em, a), (int(x), int(y + li * lh - 38))); x += em.width + f.getlength(" "); i += 1; continue
            d.text((x, y + li * lh), wd, font=f, fill=INK + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if when: tdraw(d, 60, ph - 34, when, SG(24, 400), (118, 112, 102, 255), 0)
    im = layer(); px = int(W / 2 - pw / 2); py = int(H / 2 - ph / 2 - (24 if note else 0))
    s = ease(seg(t, 0, 0.55)); im.alpha_composite(fade(pl, s), (px, int(py + (1 - s) * 30)))
    if note:
        dd = ImageDraw.Draw(im); tdraw(dd, W / 2, py + ph + 58, note.upper(), SG(22, 600), GFLAT + (int(255 * ease(seg(t, 0.9, 1.4))),), 4, "c")
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def board(t, dur, kicker, rows, note="", cols=("", "", "")):
    """Engraved plaque (no box): gilt small-caps kicker between ringed rules; rows with dot leaders. rows =
    (label, value, note, hi) with hi 1 = gilt (gold era / Eugene), -1 = tarnish (the fall), 0 = ivory."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.78 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(92, int(620 / max(1, n))); x0, x2 = 330, W - 330; top = H / 2 - (n * rh) / 2 + 30
    im = layer(); d = ImageDraw.Draw(im)
    g = ease(seg(t, 0.05, 0.7))
    tdraw(d, W / 2, top - 70, kicker.upper(), SG(24, 600), GFLAT + (int(255 * g),), 5, "c")
    rule(d, W / 2 - (W / 2 - x0) * g, W / 2 + (W / 2 - x0) * g, top - 40, g)
    fl = SER(int(rh * 0.62)); fv = SER(int(rh * 0.74)); fn = SG(int(rh * 0.25), 500)
    for i, (a, b, c, hi) in enumerate(rows):
        kr = seg(t, 0.35 + i * 0.2, 0.85 + i * 0.2)
        if kr <= 0: continue
        y = top + i * rh + rh * 0.72; ka = ease(kr)
        tone = "gilt" if hi == 1 else ("tarnish" if hi == -1 else "ivory")
        im.alpha_composite(paint(foil(tmask((x0, y), a, fl), kr), "ivory" if hi != -1 else "dim"))
        vw = fv.getlength(b); xv = x2 - vw
        im.alpha_composite(gold_text((xv, y + 3), b, fv, kr, tone) if tone != "ivory" else paint(foil(tmask((xv, y + 3), b, fv), kr), "ivory"))
        lx0 = x0 + fl.getlength(a) + 24; lx1 = xv - (fn.getlength(c.upper()) + 50 if c else 24)
        xx = lx0
        while xx < lx1 * ka + lx0 * (1 - ka): d.ellipse([xx, y - 5, xx + 3, y - 2], fill=DIM + (int(170 * ka),)); xx += 14
        if c: tdraw(d, xv - 24, y - 4, c.upper(), fn, (GFLAT if hi == 1 else (TT if hi == -1 else DIM)) + (int(255 * ka),), 2, "r")
    yb = top + n * rh + 18; rule(d, W / 2 - (W / 2 - x0) * g, W / 2 + (W / 2 - x0) * g, yb, g)
    if note: tdraw(d, W / 2, yb + 54, note, SG(22, 400), DIM + (int(255 * ease(seg(t, 0.6 + n * 0.2, 1.1 + n * 0.2))),), 1, "c")
    out.alpha_composite(fade(shade(im, 18, 0.6), k * fo)); return out


def tally(t, dur, kicker, rows, note=""):
    """Who wasn't there: each name in ivory serif, its reason in small caps, then a tarnish strike runs through it."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.8 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(104, int(660 / max(1, n))); x0 = 300; top = H / 2 - n * rh / 2 + 40
    im = layer(); d = ImageDraw.Draw(im); g = ease(seg(t, 0.05, 0.7))
    tdraw(d, x0, top - 64, kicker.upper(), SG(24, 600), GFLAT + (int(255 * g),), 5)
    fN = SER(int(rh * 0.72)); fR = SG(int(rh * 0.24), 500)
    for i, row in enumerate(rows):   # row = (name, reason[, appear-at seconds]) so each name lands when the VO says it
        nm, why = row[:2]; t0 = row[2] if len(row) > 2 else 0.4 + i * 0.55; kr = seg(t, t0, t0 + 0.5)
        if kr <= 0: continue
        y = top + i * rh + rh * 0.7; wN = fN.getlength(nm)
        im.alpha_composite(paint(foil(tmask((x0, y), nm, fN), kr), "ivory"))
        tdraw(d, x0 + wN + 40, y - 8, why.upper(), fR, DIM + (int(255 * ease(kr)),), 3)
        s = ease(seg(t, t0 + 0.45, t0 + 0.85))
        if s > 0: d.line([(x0 - 10, y - fN.size * 0.27), (x0 - 10 + (wN + 20) * s, y - fN.size * 0.27)], fill=TT + (240,), width=4)
    tn = max((r[2] if len(r) > 2 else 0.4 + i * 0.55) for i, r in enumerate(rows)) + 0.9 if rows else 0
    if note: tdraw(d, x0, top + n * rh + 50, note.upper(), SG(24, 600), GFLAT + (int(255 * ease(seg(t, tn, tn + 0.5))),), 4)
    out.alpha_composite(fade(shade(im, 18, 0.6), k * fo)); return out


def headline(t, dur, outlet, text, date_=""):
    k = life(t, dur, 0.5, 0.45); out = scrim(0.55 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = SER(70); lines = _wrap(text.split(), f, 1080)
    pw = 1240; ph = 180 + len(lines) * 80; pl = _paper(pw, ph, len(text) % 5); d = ImageDraw.Draw(pl)
    tdraw(d, 64, 70, outlet.upper(), SG(22, 700), GB + (255,), 4); d.line([(64, 92), (pw - 64, 92)], fill=GB + (160,), width=1)
    if date_: tdraw(d, pw - 64, 70, date_.upper(), SG(18, 500), (118, 112, 102, 255), 2, "r")
    for i, ln in enumerate(lines):
        a = ease(seg(t, 0.3 + i * 0.25, 0.8 + i * 0.25)); d.text((64, 176 + i * 80), " ".join(ln), font=f, fill=INK + (int(255 * a),), anchor="ls")
    im = layer(); px, py = int(W / 2 - pw / 2), int(H / 2 - ph / 2); s = ease(seg(t, 0, 0.55))
    im.alpha_composite(fade(pl, s), (px, int(py + (1 - s) * 30)))
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def stamp(t, dur, text, sub="", col=None):
    """A verdict tag, upper right: serif caps between two gilt hairlines with ring ends; sub in small caps."""
    k = life(t, dur, 0.3, 0.45)
    if k <= 0: return layer()
    fT = SER(70); fS = SG(20, 600); tone = "tarnish" if col == "tarnish" else "gilt"
    wT = max(tw(text.upper(), fT, 3), tw(sub.upper(), fS, 3) if sub else 0) + 40
    s = layer(); d = ImageDraw.Draw(s); x1 = W - 120; x0 = x1 - wT; y0 = 120
    g = ease(seg(t, 0, 0.5)); rule(d, x1 - wT * g, x1, y0, g); rule(d, x1 - wT * g, x1, y0 + (128 if sub else 100), g)
    s.alpha_composite(gold_text(((x0 + x1) / 2, y0 + 76), text.upper(), fT, seg(t, 0.1, 0.6), tone, "ms", tr=3))
    if sub: tdraw(d, (x0 + x1) / 2, y0 + 112, sub.upper(), fS, IVORY + (230,), 3, "c")
    return fade(shade(s, 10, 0.6), k)


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = SG(17, 500); w = tw(text, f, 1)
    tdraw(d, W - 64 - w, H - 46, text, f, IVORY + (int(200 * a),), 1)
    d.ellipse([W - 64 - w - 22, H - 57, W - 64 - w - 12, H - 47], outline=GFLAT + (int(230 * a),), width=1)
    return shade(im, 5, 0.6)


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, headline=headline, post=post, tally=tally)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bgs = [Image.open(p).convert("RGBA").resize((W, H)) for p in sys.argv[2:]]
    tests = [
        ("title", 4, ("title", "Paris · August 6, 2024", "Three golds. One asterisk."), 1.4, 0),
        ("number_fall", 4, ("number", "21.83", "Olympic final", "Slower than she ran at her own trials. Twice.", None, "fall"), 3.0, 0),
        ("tally", 6, ("tally", "Not in the Paris 200 final", [("Shericka Jackson", "21.41 PB · hurt, DNS"), ("Elaine Thompson-Herah", "Achilles · no team"),
                     ("Shelly-Ann Fraser-Pryce", "100 only"), ("Melissa Jefferson", "didn't run the 200"), ("Christine Mboma", "not allowed to run")],
                     "Five of the best. Zero in the race."), 4.6, 1),
        ("board", 6, ("board", "Gabby's fastest 200s", [("Eugene · 2023", "21.60", "Eugene", 1), ("Eugene · 2024", "21.61", "Eugene", 1),
                     ("Eugene · Trials", "21.78", "Eugene", 1), ("Texas A&M · 2026", "21.70", "+0.7 tailwind", 0),
                     ("Ultimate · Sept '26", "21.77", "MJW 21.47", -1), ("Paris final", "21.83", "", -1), ("Worlds", "21.81", "", -1)],
                     "Everything under 21.8 away from Eugene came with help."), 4.6, 2),
        ("post", 6, ("post", "Gabby Thomas", "@itsgabbyt", "This grown man followed me around the track as I took pictures and signed autographs for fans (mostly children) shouting personal insults - anybody who enables him online is gross",
                     "May 2025", "followed me around the track", "His own video: he heckled every race"), 4.8, 3),
        ("chapter", 4, ("chapter", "02", "The Gold"), 1.8, 0),
        ("quote", 5, ("quote", "What she said on the tweet was absolute lie. It was done for sympathy.", "Mr. 100K A Day"), 3.6, 3),
        ("wipe", 4, ("wipe", ["Da clock ain't no hater."], ""), 2.0, 2),
        ("iname", 5, ("iname", "Gabby Thomas", "3x Olympic gold · Paris 2024", "Harvard · Texas"), 1.4, 0),
        ("stamp", 3, ("stamp", "Blocked", "Instagram · Aug 2024"), 1.2, 0),
    ]
    for nm, dur, spec, at, bi in tests:
        fr = bgs[min(bi, len(bgs) - 1)].copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=88)
    fr = bgs[0].copy(); fr.alpha_composite(K.KINDS["number"](0.6, 4, "21.83", "Olympic final", "", None, "fall")); fr.convert("RGB").save(f"{o}/number_mid.jpg", quality=88)
    print("ok")
