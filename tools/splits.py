"""SPLITS: visual identity for the Yaseen Abdalla 2:03:30 video (6 Dec 2026).

Built from the story: a man who let the race clock do the talking in the rain in Valencia (2nd, 2:03:30, for Sudan),
and a man who sells coaching off an "American record" line in his bio. Two kinds of paper: the timing slip and
the receipt. Everything looks like race timing: chip mats, split lines, thermal printouts.
  - type: Syne (wide, sharp grotesk) for headlines and names, Martian Mono for every time, split and data line,
    Fraunces Italic for quotes. No Inter/Anton/Bebas, no pills, no glass boxes, no yellow numbers.
  - palette: wet asphalt (near-black blue-grey), thermal paper white, Sudan green as the one accent; Sudan red only
    for claims that get struck through. Cold LED white for the race clock.
  - motifs: times tick in like a gantry clock (digits settle left to right, the last ones flicker); a km split
    line (0 . 5 . 10 ... 42.2) draws across with a runner dot; results and his sales pitch print as thermal slips
    with perforated edges, line by line like a printer; claims get a red strike and a green correction typed under;
    fine rain streaks drift through every scrim (race day was wet).
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern).
"""
import math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
SY_, MM_, FI_, BG_ = f"{FD}/Syne[wght].ttf", f"{FD}/MartianMono[wdth,wght].ttf", f"{FD}/Fraunces-Italic.ttf", f"{FD}/BricolageGrotesque[opsz,wdth,wght].ttf"
ASPH = (11, 15, 18); PAPER = (236, 237, 231); LED = (226, 240, 236); DIM = (128, 140, 142)
GREEN = (20, 168, 92); GDEEP = (0, 112, 60); RED = (214, 40, 56); INK = (20, 22, 24)


@lru_cache(256)
def _font(path, size, axes=None):
    f = ImageFont.truetype(path, int(size))
    if axes is not None:
        try: f.set_variation_by_axes(list(axes))
        except Exception: pass
    return f


def SY(s, w=700): return _font(SY_, s, (w,))
def MONO(s, w=500, wd=100): return _font(MM_, s, (wd, w))
def ITA(s): return _font(FI_, s)
def BRI(s, w=600): return _font(BG_, s, (24, 100, w))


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


@lru_cache(4)
def _rain_tile(seed=7):
    """Fine diagonal rain streaks, 1920x2160 so it can scroll."""
    rng = np.random.default_rng(seed); im = Image.new("L", (W, H * 2), 0); d = ImageDraw.Draw(im)
    for _ in range(520):
        x = rng.uniform(-200, W); y = rng.uniform(0, H * 2); L = rng.uniform(28, 90); a = int(rng.uniform(18, 60))
        d.line([(x, y), (x + L * 0.22, y + L)], fill=a, width=1)
    return im.filter(ImageFilter.GaussianBlur(0.6))


def rain(t, a=1.0):
    if a <= 0: return layer()
    tile = _rain_tile(); off = int((t * 900) % H)
    m = tile.crop((0, H - off, W, 2 * H - off)).point(lambda v: int(v * a))
    im = Image.new("RGBA", (W, H), LED + (0,)); im.putalpha(m); return im


def scrim(a, where="full", t=0.0, wet=True):
    im = layer()
    if a <= 0: return im
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = ASPH
    if where == "full":
        y = np.arange(H, dtype=np.float32)[:, None]; x = np.arange(W, dtype=np.float32)[None, :]
        v = 0.84 + 0.16 * np.clip(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2, 0, 1)
        g[..., 3] = np.clip(255 * a * v, 0, 255).astype(np.uint8)
    elif where == "bottom":
        y = np.arange(H, dtype=np.float32); ramp = np.clip((y - H * 0.40) / (H * 0.60), 0, 1) ** 1.25
        g[..., 3] = (255 * a * ramp)[:, None].astype(np.uint8)
    elif where == "left":
        x = np.arange(W, dtype=np.float32); ramp = np.clip(1 - x / (W * 0.62), 0, 1) ** 1.2
        g[..., 3] = (255 * a * ramp)[None, :].astype(np.uint8)
    im = Image.fromarray(g, "RGBA")
    if wet and where == "full": im.alpha_composite(rain(t, 0.55 * a))
    return im


def clock(final, k, t=0.0):
    """Gantry-clock reveal: digits settle left to right; unsettled digits flicker."""
    if k >= 1: return final
    idx = [i for i, c in enumerate(final) if c.isdigit()]
    if not idx: return final
    n = len(idx); settled = int(n * ease(k)); out = list(final)
    for j, i in enumerate(idx):
        if j >= settled: out[i] = str(int((t * 37 + j * 7) * 3) % 10)
    return "".join(out)


def tick(d, x0, x1, y, a, col=GREEN, n=0):
    """Hairline with chip-mat ticks."""
    if x1 <= x0 or a <= 0: return
    d.line([(x0, y), (x1, y)], fill=col + (int(220 * a),), width=2)
    for x in (x0, x1): d.line([(x, y - 9), (x, y + 9)], fill=col + (int(240 * a),), width=2)
    if n:
        for i in range(1, n): xx = x0 + (x1 - x0) * i / n; d.line([(xx, y - 5), (xx, y + 5)], fill=col + (int(160 * a),), width=1)


def _wrap(words, f, maxw):
    lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > maxw: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    return lines


def _reveal(im, k, soft=0.18):
    """Left-to-right wipe reveal of a layer."""
    if k >= 1: return im
    if k <= 0: return layer()
    bb = im.getbbox()
    if not bb: return im
    x0, _, x1, _ = bb; a = np.asarray(im.split()[3], np.float32).copy()
    xx = (np.arange(W, dtype=np.float32) - x0) / max(1, x1 - x0)
    f = np.clip((ease(k) * (1 + soft) - xx) / soft, 0, 1)
    o = im.copy(); o.putalpha(Image.fromarray((a * f[None, :]).astype(np.uint8), "L")); return o


# ------------------------------------------------------------------ paper
def _thermal(w, h, seed=0):
    """Thermal paper slip with perforated (zig-zag) top and bottom edges."""
    rng = np.random.default_rng(seed)
    col = np.array(PAPER, np.float32)[None, None, :] + rng.normal(0, 1.4, (h, w, 1)) - np.linspace(0, 6, h)[:, None, None]
    im = Image.fromarray(np.concatenate([col.clip(0, 255), np.full((h, w, 1), 255, np.float32)], -1).astype(np.uint8), "RGBA")
    m = Image.new("L", (w, h), 255); d = ImageDraw.Draw(m); z = 14
    for x in range(0, w + z, z):
        d.polygon([(x, 0), (x + z / 2, 9), (x + z, 0)], fill=0); d.polygon([(x, h), (x + z / 2, h - 9), (x + z, h)], fill=0)
    im.putalpha(m); return im


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=44):
    """Interview subtitles: Bricolage, spoken word paper-white, rest dim, a green chip tick under the spoken word."""
    f = BRI(size, 560); maxw = W - 520; lines, cur = [], []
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
            c = tuple(int(DIM[i] + (PAPER[i] - DIM[i]) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w0 + 0.08)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.3)))
            if u > 0: d.line([(x, y0 + li * lh + 12), (x + f.getlength(w), y0 + li * lh + 12)], fill=GREEN + (int(220 * k * u),), width=3)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.4, W, H], fill=(0, 0, 0, int(115 * k)))
    band = band.filter(ImageFilter.GaussianBlur(34)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Name card, upper left: mono bib-style line, wide Syne name wiping in, chip-tick rule, role."""
    L = min(dur, 5.0); k = 1 - inout(seg(t, L - 0.45, L))
    if k <= 0: return layer()
    im = layer(); d = ImageDraw.Draw(im); x, y = 130, 232
    fN = SY(84, 760)
    while fN.getlength(nm) > 1100: fN = SY(fN.size - 4, 760)
    wN = fN.getlength(nm)
    if where: tdraw(d, x, y - 98, where.upper(), MONO(18, 500), GREEN + (int(255 * ease(seg(t, 0.3, 0.8))),), 2)
    nl = layer(); ImageDraw.Draw(nl).text((x - 2, y), nm, font=fN, fill=PAPER + (255,), anchor="ls"); im.alpha_composite(_reveal(nl, seg(t, 0.0, 0.7)))
    tick(d, x, x + max(wN, 420) * ease(seg(t, 0.25, 1.0)), y + 28, 1, n=8)
    if role: tdraw(d, x, y + 76, role, BRI(28, 520), PAPER + (int(235 * ease(seg(t, 0.45, 0.9))),), 0)
    return fade(shade(im, 16, 0.65), k)


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl", code=None):
    k = life(t, dur, 0.5, 0.45); out = scrim(0.66 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 130, H - 170
    f = SY(120, 780)
    while f.getlength(headline) > W - 260: f = SY(f.size - 6, 780)
    hw = f.getlength(headline)
    tdraw(d, x, y - f.size * 0.92 - 18, kicker.upper(), MONO(22, 600), GREEN + (int(255 * ease(seg(t, 0.1, 0.5))),), 2)
    hl = layer(); ImageDraw.Draw(hl).text((x - 4, y), headline, font=f, fill=PAPER + (255,), anchor="ls"); im.alpha_composite(_reveal(hl, seg(t, 0.1, 0.85)))
    tick(d, x, x + max(hw, 620) * ease(seg(t, 0.3, 1.1)), y + 34, 0.9, n=10)
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def number(t, dur, value, label, sub="", scale=None, tone="green"):
    """A big race-clock time. tone 'green' (his), 'led' (neutral), 'red' (a claim)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.84 * k, t=t)
    f = MONO(250, 640)
    while f.getlength(value) > W - 360: f = MONO(f.size - 10, 640)
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2 + 60
    col = {"green": LED, "led": LED, "red": RED}.get(tone, LED)
    v = clock(value, seg(t, 0.05, 1.0), t)
    vw = f.getlength(value); x0 = W / 2 - vw / 2
    glow = layer(); ImageDraw.Draw(glow).text((x0, cy), v, font=f, fill=(col if tone != "green" else GREEN) + (160,), anchor="ls")
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(22)))
    d.text((x0, cy), v, font=f, fill=col + (int(255 * ease(seg(t, 0, 0.3))),), anchor="ls")
    g = ease(seg(t, 0.2, 1.0)); tick(d, W / 2 - (vw / 2 + 40) * g, W / 2 + (vw / 2 + 40) * g, cy + 50, g, GREEN if tone != "red" else RED, 8)
    ly = cy + 120
    tdraw(d, W / 2, ly, label.upper(), SY(34, 700), PAPER + (int(255 * ease(seg(t, 0.4, 0.9))),), 4, "c")
    if sub: tdraw(d, W / 2, ly + 50, sub, BRI(26, 480), DIM + (int(240 * ease(seg(t, 0.9, 1.4))),), 0, "c")
    out.alpha_composite(fade(shade(im, 18), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate: a km marker (mono numerals in a split box) and the title in wide Syne, rain over asphalt."""
    k = life(t, dur, 0.4, 0.5); out = scrim(0.94 * k, t=t); fo = 1 - inout(seg(t, dur - 0.5, dur))
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2 - 110
    lab = f"KM {num}" if str(num).replace('.', '').isdigit() else str(num)
    fK = MONO(64, 600); kw = fK.getlength(lab) + 60; g = ease(seg(t, 0.05, 0.6))
    d.rectangle([W / 2 - kw / 2, cy - 62, W / 2 + kw / 2, cy + 30], outline=GREEN + (int(255 * g),), width=3)
    d.text((W / 2, cy + 4), clock(lab, seg(t, 0.1, 0.7), t), font=fK, fill=LED + (int(255 * g),), anchor="ms")
    fT = SY(132, 800)
    while fT.getlength(ttl) > 1600: fT = SY(fT.size - 6, 800)
    tl = layer(); ImageDraw.Draw(tl).text((W / 2, H / 2 + 150), ttl, font=fT, fill=PAPER + (255,), anchor="ms"); im.alpha_composite(_reveal(tl, seg(t, 0.35, 1.1)))
    gg = ease(seg(t, 0.7, 1.5)); hw = fT.getlength(ttl) / 2 + 60; tick(d, W / 2 - hw * gg, W / 2 + hw * gg, H / 2 + 200, gg, n=12)
    out.alpha_composite(fade(shade(im, 18, 0.5), fo)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.55 * k, t=t); im = layer(); d = ImageDraw.Draw(im)
    f = SY(110, 760); tl = layer(); ImageDraw.Draw(tl).text((W / 2, H / 2 + 40), text, font=f, fill=PAPER + (255,), anchor="ms")
    im.alpha_composite(_reveal(tl, seg(t, 0.05, 0.8)))
    if sub: tdraw(d, W / 2, H / 2 + 112, sub.upper(), MONO(22, 600), GREEN + (int(240 * ease(seg(t, 0.5, 1.0))),), 2, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=112, last="green"):
    """Statement: wide Syne lines wiping in; the last line in Sudan green (or red for a claim)."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.76 * k, t=t)
    f = SY(size, 780)
    for ln in lines:
        while f.getlength(ln) > W - 240: f = SY(f.size - 6, 780)
    im = layer(); d = ImageDraw.Draw(im); lh = f.size * 1.12; y = H / 2 - (len(lines) - 1) * lh / 2 + f.size * 0.32
    if kicker: tdraw(d, W / 2, y - f.size - 16, kicker.upper(), MONO(22, 600), DIM + (240,), 2, "c")
    for i, ln in enumerate(lines):
        kk = seg(t, 0.1 + 0.45 * i, 0.8 + 0.45 * i)
        col = PAPER
        if i == len(lines) - 1 and len(lines) > 1: col = GREEN if last == "green" else (RED if last == "red" else PAPER)
        tl = layer(); ImageDraw.Draw(tl).text((W / 2, y + i * lh), ln, font=f, fill=col + (255,), anchor="ms"); im.alpha_composite(_reveal(tl, kk))
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who=""):
    """On-screen quote: Fraunces italic words settling in, a green split bar on the left, mono attribution."""
    out = scrim(0.76 * life(t, dur, 0.5, 0.45), t=t); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = ITA(74); words = text.split(); lines = _wrap(words, f, 1300)
    lh = 92; bh = len(lines) * lh; x0 = 300; y0 = H / 2 - bh / 2 + 56
    im = layer(); d = ImageDraw.Draw(im)
    g = ease(seg(t, 0, 0.6)); d.rectangle([x0 - 70, y0 - 70, x0 - 62, y0 - 70 + (bh + 20) * g], fill=GREEN + (255,))
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); i = 0
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            a = ease(seg(t, 0.25 + i * per, 0.25 + i * per + 0.4)); dy = (1 - a) * 10
            d.text((x, y0 + li * lh + dy), wd, font=f, fill=PAPER + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.25 + n * per, 0.85 + n * per)); yy = y0 + bh + 20
        tdraw(d, x0, yy, "— " + who.upper(), MONO(22, 600), GREEN + (int(255 * a),), 1)
    out.alpha_composite(fade(shade(im, 18, 0.6), fo)); return out


def post(t, dur, who, handle, text, when="", mark=None, note="", strike=None, fix=None):
    """His post / bio, printed as a thermal slip line by line. strike = phrase to strike in red; fix = the
    correction typed under it in green mono. mark = phrase underlined in green."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.62 * k, t=t); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = BRI(40, 520); words = text.split(); lines = _wrap(words, f, 1000)
    pw = 1180; lh = 58; ph = 200 + len(lines) * lh + (56 if when else 20) + (70 if fix else 0)
    pl = _thermal(pw, ph, len(text) % 7); d = ImageDraw.Draw(pl)
    d.ellipse([52, 48, 124, 120], outline=GDEEP + (255,), width=3); d.text((88, 98), (who[:1] or "?").upper(), font=SY(40, 800), fill=GDEEP + (255,), anchor="ms")
    d.text((146, 82), who, font=SY(32, 760), fill=INK + (255,), anchor="ls")
    d.text((146, 118), handle, font=MONO(20, 400), fill=(110, 112, 110, 255), anchor="ls")
    d.line([(52, 150), (pw - 52, 150)], fill=(150, 150, 146, 255), width=1)
    n = len(words); per = min(0.14, max(0.05, dur * 0.42 / max(1, n))); i = 0; y = 206
    def find(ph_):
        if not ph_: return -1, 0
        mw = ph_.split()
        for j in range(n - len(mw) + 1):
            if [w.strip(",.!?…()\"").lower() for w in words[j:j + len(mw)]] == [w.strip(",.!?…()\"").lower() for w in mw]: return j, len(mw)
        return -1, 0
    ms, ml = find(mark); ss, sl = find(strike); spans = {}
    for li, ln in enumerate(lines):
        x = 60
        for wd in ln:
            a = ease(seg(t, 0.35 + i * per, 0.35 + i * per + 0.25)); ww = f.getlength(wd)
            spans[i] = (x, y + li * lh, ww)
            d.text((x, y + li * lh), wd, font=f, fill=INK + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if ms >= 0:
        u = ease(seg(t, 0.6 + (ms + ml) * per, 1.1 + (ms + ml) * per))
        for j in range(ms, ms + ml):
            x, yy, ww = spans[j]; d.rectangle([x - 2, yy + 8, x + ww * u + (f.getlength(" ") if j < ms + ml - 1 else 0), yy + 13], fill=GREEN + (int(230 * u),))
    if ss >= 0:
        t0 = 0.9 + (ss + sl) * per; u = ease(seg(t, t0, t0 + 0.5))
        for j in range(ss, ss + sl):
            x, yy, ww = spans[j]; e = x + (ww + (f.getlength(" ") if j < ss + sl - 1 else 0)) * u
            if u > 0: d.line([(x - 4, yy - 13), (e, yy - 13)], fill=RED + (255,), width=5)
        if fix:
            fx = spans[ss][0]; fy = spans[ss + sl - 1][1] + 62
            typed = fix[:int(len(fix) * seg(t, t0 + 0.5, t0 + 0.5 + 0.04 * len(fix)))]
            d.text((fx, fy), typed, font=MONO(30, 640), fill=GDEEP + (255,), anchor="ls")
    if when: tdraw(d, 60, ph - 36, when.upper(), MONO(20, 400), (110, 112, 110, 255), 1)
    im = layer(); px = int(W / 2 - pw / 2); py = int(H / 2 - ph / 2 - (24 if note else 0))
    s = ease(seg(t, 0, 0.55)); cut = int(ph * s)
    if cut > 0: im.alpha_composite(pl.crop((0, 0, pw, cut)), (px, py))
    if note:
        dd = ImageDraw.Draw(im); tdraw(dd, W / 2, py + ph + 58, note.upper(), MONO(22, 600), GREEN + (int(255 * ease(seg(t, 0.9, 1.4))),), 2, "c")
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def board(t, dur, kicker, rows, note="", cols=("", "", "")):
    """Results slip: thermal printout, rows print one by one: (label, value, note, hi) hi 1 = green (Yaseen),
    -1 = red/struck, 0 = ink."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.7 * k, t=t); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(82, int(600 / max(1, n))); pw = 1240; ph = 170 + n * rh + (70 if note else 30)
    pl = _thermal(pw, ph, n); d = ImageDraw.Draw(pl)
    tdraw(d, pw / 2, 74, kicker.upper(), MONO(26, 700), INK + (255,), 2, "c")
    tdraw(d, pw / 2, 74 + 2, "", MONO(10), INK + (255,))
    for xx in range(52, pw - 52, 16): d.line([(xx, 104), (xx + 8, 104)], fill=(120, 120, 116, 255), width=2)
    fl = MONO(int(rh * 0.40), 560); fv = MONO(int(rh * 0.48), 720); fn = MONO(int(rh * 0.26), 500)
    for i, (a, b, c, hi) in enumerate(rows):
        kr = seg(t, 0.35 + i * 0.22, 0.6 + i * 0.22)
        if kr <= 0: continue
        y = 150 + i * rh + rh * 0.62; col = GDEEP if hi == 1 else (RED if hi == -1 else INK)
        if hi == 1: d.rectangle([40, y - rh * 0.62, pw - 40, y + rh * 0.26], fill=(210, 232, 216, int(255 * ease(kr))))
        d.text((64, y), a, font=fl, fill=col + (int(255 * ease(kr)),), anchor="ls")
        d.text((pw - 64, y), clock(b, seg(t, 0.35 + i * 0.22, 0.9 + i * 0.22), t), font=fv, fill=col + (int(255 * ease(kr)),), anchor="rs")
        if c: d.text((pw - 64 - fv.getlength(b) - 30, y - 2), c.upper(), font=fn, fill=(110, 112, 110, int(255 * ease(kr))), anchor="rs")
        if hi == -1:
            s = ease(seg(t, 0.8 + i * 0.22, 1.2 + i * 0.22))
            if s > 0: d.line([(56, y - rh * 0.16), (56 + (pw - 112) * s, y - rh * 0.16)], fill=RED + (255,), width=4)
    if note:
        a = ease(seg(t, 0.6 + n * 0.22, 1.1 + n * 0.22)); tdraw(d, pw / 2, ph - 40, note, BRI(24, 520), (90, 92, 90, int(255 * a)), 0, "c")
    im = layer(); px = int(W / 2 - pw / 2); py = int(H / 2 - ph / 2)
    cut = int(ph * ease(seg(t, 0, 0.5)))
    if cut > 0: im.alpha_composite(pl.crop((0, 0, pw, cut)), (px, py))
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def splitline(t, dur, kicker, marks, note=""):
    """The race on a km line: marks = [(km, label, time, hi)], a runner dot travels 0 -> 42.2."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.82 * k, t=t); fo = 1 - inout(seg(t, dur - 0.45, dur))
    im = layer(); d = ImageDraw.Draw(im); x0, x1, y = 200, W - 200, H / 2 + 60
    g = ease(seg(t, 0.05, 0.8))
    tdraw(d, x0, y - 230, kicker.upper(), MONO(24, 600), GREEN + (int(255 * g),), 2)
    d.line([(x0, y), (x0 + (x1 - x0) * g, y)], fill=DIM + (220,), width=3)
    for km in (0, 5, 10, 15, 20, 25, 30, 35, 40, 42.195):
        xx = x0 + (x1 - x0) * km / 42.195
        if xx > x0 + (x1 - x0) * g: continue
        d.line([(xx, y - 10), (xx, y + 10)], fill=DIM + (230,), width=2)
        d.text((xx, y + 46), "FIN" if km > 42 else str(int(km)), font=MONO(20, 500), fill=DIM + (230,), anchor="ms")
    p = ease(seg(t, 0.6, max(1.6, dur - 1.2))); last = max([m[0] for m in marks] + [0.0])
    run = last * p; xr = x0 + (x1 - x0) * run / 42.195
    d.line([(x0, y), (xr, y)], fill=GREEN + (255,), width=5)
    for i, (km, lab, tm, hi) in enumerate(marks):
        if run + 0.01 < km: continue
        xx = x0 + (x1 - x0) * km / 42.195; up = (i % 2 == 0)
        a = ease(seg(t, 0.6 + (km / max(0.1, last)) * (max(1.6, dur - 1.2) - 0.6), 0.9 + (km / max(0.1, last)) * (max(1.6, dur - 1.2) - 0.6)))
        yy = y - 70 if up else y + 120
        d.line([(xx, y - 12), (xx, yy + (14 if up else -44))], fill=(GREEN if hi else DIM) + (int(200 * a),), width=1)
        tdraw(d, xx, yy - 4, tm, MONO(34, 680), (LED if hi else PAPER) + (int(255 * a),), 0, "c")
        tdraw(d, xx, yy + 26, lab.upper(), MONO(16, 500), DIM + (int(230 * a),), 1, "c")
    d.ellipse([xr - 12, y - 12, xr + 12, y + 12], fill=GREEN + (255,), outline=PAPER + (255,), width=3)
    if note: tdraw(d, W / 2, y + 230, note, BRI(28, 520), PAPER + (int(255 * ease(seg(t, dur - 1.6, dur - 1.0))),), 0, "c")
    out.alpha_composite(fade(shade(im, 16, 0.6), k * fo)); return out


def tally(t, dur, kicker, rows, note=""):
    """Claims list: each line in Syne, a red strike runs through, a green mono correction types in.
    rows = (claim, correction[, appear-at])."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.8 * k, t=t); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(150, int(680 / max(1, n))); x0 = 260; top = H / 2 - n * rh / 2 + 30
    im = layer(); d = ImageDraw.Draw(im); g = ease(seg(t, 0.05, 0.7))
    tdraw(d, x0, top - 50, kicker.upper(), MONO(24, 600), GREEN + (int(255 * g),), 2)
    fN = SY(int(rh * 0.46), 760); fR = MONO(int(rh * 0.2), 600)
    for i, row in enumerate(rows):
        nm, fix = row[:2]; t0 = row[2] if len(row) > 2 else 0.4 + i * 0.9; kr = seg(t, t0, t0 + 0.45)
        if kr <= 0: continue
        y = top + i * rh + rh * 0.5; wN = fN.getlength(nm)
        tl = layer(); ImageDraw.Draw(tl).text((x0, y), nm, font=fN, fill=PAPER + (255,), anchor="ls"); im.alpha_composite(_reveal(tl, kr))
        s = ease(seg(t, t0 + 0.45, t0 + 0.8))
        if s > 0: d.line([(x0 - 8, y - fN.size * 0.3), (x0 - 8 + (wN + 16) * s, y - fN.size * 0.3)], fill=RED + (250,), width=5)
        if fix:
            typed = fix[:int(len(fix) * seg(t, t0 + 0.8, t0 + 0.8 + 0.035 * len(fix)))]
            d.text((x0, y + rh * 0.34), typed, font=fR, fill=GREEN + (255,), anchor="ls")
    tn = (max((r[2] if len(r) > 2 else 0.4 + i * 0.9) for i, r in enumerate(rows)) + 1.6) if rows else 0
    if note: tdraw(d, x0, top + n * rh + 40, note.upper(), MONO(24, 600), PAPER + (int(255 * ease(seg(t, tn, tn + 0.5))),), 2)
    out.alpha_composite(fade(shade(im, 18, 0.6), k * fo)); return out


def headline(t, dur, outlet, text, date_=""):
    k = life(t, dur, 0.5, 0.45); out = scrim(0.55 * k, t=t); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = SY(64, 760); lines = _wrap(text.split(), f, 1100)
    pw = 1240; ph = 180 + len(lines) * 78; pl = _thermal(pw, ph, len(text) % 5); d = ImageDraw.Draw(pl)
    tdraw(d, 64, 74, outlet.upper(), MONO(22, 700), GDEEP + (255,), 2); d.line([(64, 96), (pw - 64, 96)], fill=(140, 140, 136, 255), width=1)
    if date_: tdraw(d, pw - 64, 74, date_.upper(), MONO(18, 500), (110, 112, 110, 255), 1, "r")
    for i, ln in enumerate(lines):
        a = ease(seg(t, 0.3 + i * 0.25, 0.8 + i * 0.25)); d.text((64, 178 + i * 78), " ".join(ln), font=f, fill=INK + (int(255 * a),), anchor="ls")
    im = layer(); px, py = int(W / 2 - pw / 2), int(H / 2 - ph / 2); cut = int(ph * ease(seg(t, 0, 0.5)))
    if cut > 0: im.alpha_composite(pl.crop((0, 0, pw, cut)), (px, py))
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def stamp(t, dur, text, sub="", col=None):
    """Verdict tag, upper right: a mono split-box like a timing-mat readout. col 'red' for a claim."""
    k = life(t, dur, 0.3, 0.45)
    if k <= 0: return layer()
    c = RED if col == "red" else GREEN
    fT = SY(58, 800); fS = MONO(18, 600)
    wT = max(fT.getlength(text.upper()) + 20, (tw(sub.upper(), fS, 2) if sub else 0)) + 60
    s = layer(); d = ImageDraw.Draw(s); x1 = W - 110; x0 = x1 - wT; y0 = 110; h = 118 if sub else 92
    g = ease(seg(t, 0, 0.4)); d.rectangle([x1 - wT * g, y0, x1, y0 + h], fill=ASPH + (int(215 * g),), outline=c + (255,), width=3)
    d.rectangle([x1 - wT * g, y0, x1 - wT * g + 10, y0 + h], fill=c + (255,))
    if g > 0.6:
        tl = layer(); ImageDraw.Draw(tl).text(((x0 + x1) / 2 + 6, y0 + 66), text.upper(), font=fT, fill=PAPER + (255,), anchor="ms"); s.alpha_composite(_reveal(tl, seg(t, 0.2, 0.6)))
        if sub: tdraw(d, (x0 + x1) / 2 + 6, y0 + 100, sub.upper(), fS, c + (240,), 2, "c")
    return fade(shade(s, 10, 0.6), k)


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = MONO(15, 500); w = tw(text, f, 0)
    tdraw(d, W - 64 - w, H - 46, text, f, PAPER + (int(200 * a),), 0)
    d.rectangle([W - 64 - w - 20, H - 56, W - 64 - w - 12, H - 48], fill=GREEN + (int(230 * a),))
    return shade(im, 5, 0.6)


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, headline=headline, post=post, tally=tally, splitline=splitline)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bgs = [Image.open(p).convert("RGBA").resize((W, H)) for p in sys.argv[2:]]
    tests = [
        ("number", 4.5, ("number", "2:03:30", "Valencia · 2nd place", "Running for Sudan", None, "green"), 2.2, 0),
        ("board", 6, ("board", "Valencia Marathon · Dec 6, 2026", [("1  Tesfaye Deriba  ETH", "2:03:11", "", 0), ("2  Yaseen Abdalla  SUD", "2:03:30", "", 1),
                     ("3  Nibret Melak  ETH", "2:03:40", "", 0)], "Official result, Maratón Valencia"), 3.5, 1),
        ("post", 7, ("post", "Yaseen Abdalla", "@yaseenaabdalla", "Half Marathon American Record (59:12) @runtokairos @suunto DM \"READY\" for 1:1 Coaching",
                     "Instagram bio", "DM \"READY\" for 1:1 Coaching", "", "Half Marathon American Record", "SUDANESE RECORD"), 5.5, 2),
        ("splitline", 7, ("splitline", "How the 2:03:30 was run", [(15, "15K", "43:45", 0), (21.1, "Half", "1:01:36", 1), (25, "25K", "1:13:05", 0),
                     (30, "30K · leading", "1:27:51", 1), (42.195, "Finish", "2:03:30", 1)], "In the rain. In the lead pack. For Sudan."), 6.0, 0),
        ("chapter", 4, ("chapter", "21", "The Half"), 1.8, 1),
        ("quote", 5, ("quote", "Fastest American ever. I'm very proud of that one.", "Yaseen Abdalla"), 3.6, 2),
        ("tally", 6, ("tally", "What the bio says vs. what the clock says", [("American record holder", "represents Sudan · Rule 261", 0.4), ("Fastest American ever", "2:03:30 · Sudanese record", 1.6)], "Let the clock talk."), 5.4, 0),
        ("wipe", 4, ("wipe", ["He ain't need the bio.", "He had the clock."], ""), 2.4, 1),
        ("iname", 5, ("iname", "Yaseen Abdalla", "Sudan · 2:03:30 · 2nd in Valencia", "Bib 97"), 1.4, 2),
        ("stamp", 3, ("stamp", "Sudan record", "Valencia · 2:03:30"), 1.2, 0),
        ("title", 4, ("title", "Valencia · December 6, 2026", "2:03 in the rain."), 1.4, 1),
    ]
    for nm, dur, spec, at, bi in tests:
        fr = bgs[min(bi, len(bgs) - 1)].copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=88)
    fr = bgs[0].copy(); fr.alpha_composite(K.KINDS["number"](0.5, 4, "2:03:30", "Valencia", "", None, "green")); fr.convert("RGB").save(f"{o}/number_mid.jpg", quality=88)
    print("ok")
