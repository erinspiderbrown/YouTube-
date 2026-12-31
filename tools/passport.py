"""TWO PASSPORTS: visual identity for the Yaseen Abdalla video (4 Dec 2026).

Built from the story: an American-born runner with two passports (US + Sudan) who wants the American record while
running for Sudan. Everything looks like it was printed or stamped into a passport / an official record book.
  - type: Fraunces SemiBold (old-style document serif) for headlines and numbers, Courier Prime Bold for data, dates
    and the machine-readable line, Libre Franklin SemiBold for names and interview subtitles, Instrument Serif Italic
    for quotes. No Inter/Anton/Bebas, no pills, no glass boxes, no yellow numbers.
  - palette: passport paper (warm off-white), navy ink, one accent: visa-stamp green ink, plus a muted gilt line
    (passport cover foil) for rules.
  - motifs: text is STAMPED in (ink appears in a patchy press and fills, a soft blur settles into focus);
    paper plates with guilloche security lines; a passport machine-readable zone line (P<SDN... / P<USA...) as the
    rule under headlines; double-ruled stamp frames, slightly rotated, for stamps.
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern).
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from functools import lru_cache
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
FR, CO, LF, IS = f"{FD}/Fraunces-SemiBold.ttf", f"{FD}/CourierPrime-Bold.ttf", f"{FD}/LibreFranklin-SemiBold.ttf", f"{FD}/InstrumentSerif-Italic.ttf"
PAPER = (240, 234, 219); INK = (22, 30, 52); GREEN = (0, 150, 98); GILT = (200, 168, 104); MUTE = (150, 146, 136); WHITE = (246, 243, 236)


@lru_cache(256)
def F(path, size): return ImageFont.truetype(path, int(size))
def SER(s): return F(FR, s)
def MONO(s): return F(CO, s)
def NUM(s): return F(f"{FD}/PlayfairDisplay-Black.ttf", s)  # lining figures: Fraunces 3 reads like a 5
LN = ["lnum"]
def SANS(s): return F(LF, s)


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


def shade(im, r=12, a=0.55):
    al = im.split()[3]; out = layer()
    dk = Image.new("RGBA", im.size, (0, 0, 0, 0)); dk.putalpha(al.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a)))
    out.alpha_composite(dk, (0, 5)); out.alpha_composite(im); return out


def scrim(a, where="full"):
    im = layer()
    if a <= 0: return im
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = (8, 11, 20)
    if where == "full": g[..., 3] = int(255 * a)
    else:
        y = np.arange(H, dtype=np.float32); ramp = np.clip((y - H * 0.40) / (H * 0.60), 0, 1) ** 1.3
        g[..., 3] = (255 * a * ramp)[:, None].astype(np.uint8)
    return Image.fromarray(g, "RGBA")


@lru_cache(4)
def _noise(seed=0):
    rng = np.random.default_rng(seed)
    n = Image.fromarray((rng.random((H // 4, W // 4)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2)).resize((W, H), Image.BILINEAR)
    a = np.asarray(n).astype(np.float32); a = (a - a.min()) / (a.max() - a.min() + 1e-6)
    fine = rng.random((H, W)).astype(np.float32)
    return np.clip(a * 0.75 + fine * 0.25, 0, 1)


def ink(im, k, seed=0):
    """Stamp the drawing in: ink appears patchy (paper grain) and fills in, a soft blur settles into focus.
    k 0..1; at 1 the ink keeps a faint grain, like a real stamp."""
    if k <= 0: return layer()
    a = np.asarray(im).astype(np.float32); nz = _noise(seed % 3)
    cov = np.clip((ease(k) * 1.35 - nz) / 0.35, 0, 1) * (0.9 + 0.1 * (1 - nz * 0.6))
    a[..., 3] *= cov
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    b = (1 - ease(seg(k, 0, 0.7))) * 5
    return out.filter(ImageFilter.GaussianBlur(b)) if b > 0.3 else out


@lru_cache(8)
def _paper(w, h, seed=2):
    """Passport page: warm paper, guilloche security waves in pale green/blue, a soft edge."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    base = np.array(PAPER, np.float32)[None, None, :] + rng.normal(0, 2.2, (h, w, 1))
    g = np.zeros((h, w), np.float32)
    for i in range(14):
        ph = i * 0.45; amp = 18 + 6 * np.sin(i)
        yy = (i + 0.5) * h / 14 + amp * np.sin(x / (61 + 7 * (i % 4)) + ph) + 0.5 * amp * np.sin(x / 23 + ph * 2)
        g += np.exp(-((y - yy) ** 2) / 1.4)
    for i in range(6):
        cx, cy = w * (0.15 + 0.14 * i), h * 0.5; r = np.hypot(x - cx, y - cy)
        g += 0.5 * np.exp(-((np.sin(r / 9 + i) * 9) ** 2) / 2) * (r < h * 0.7)
    g = np.clip(g, 0, 1)[..., None]
    rgb = base * (1 - 0.16 * g) + np.array((120, 170, 150), np.float32) * 0.16 * g
    a = np.full((h, w, 1), 250, np.float32)
    im = Image.fromarray(np.concatenate([rgb, a], -1).clip(0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im); d.rectangle([0, 0, w - 1, h - 1], outline=GILT + (255,), width=2)
    d.rectangle([8, 8, w - 9, h - 9], outline=GILT + (120,), width=1)
    return im


def paper(w, h, seed=2): return _paper(int(w), int(h), seed).copy()


def mrz(d, x, y, width, a, code="P<SDNABDALLA<<YASEEN", col=GILT, size=22):
    """Machine-readable passport line as a rule: grows left to right."""
    f = MONO(size); s = (code + "<" * 120); n = max(0, int(width / f.getlength("<")))
    tdraw(d, x, y, s[:n], f, col + (int(255 * a),), 0)


def rule(d, x0, x1, y, a, col=GILT):
    if x1 <= x0: return
    d.line([(x0, y), (x1, y)], fill=col + (int(255 * a),), width=2); d.line([(x0, y + 6), (x1, y + 6)], fill=col + (int(120 * a),), width=1)


def _roll(final, k):
    digs = [c for c in final if c.isdigit()]
    if not digs or k >= 1: return final
    val = int("".join(digs)); cur = str(int(val * k)).zfill(len(digs)); it = iter(cur)
    return "".join(next(it) if c.isdigit() else c for c in final)


def _rot(im, deg):
    return im.rotate(deg, resample=Image.BICUBIC, center=(W / 2, H / 2)) if deg else im


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=46):
    """Interview subtitles: Libre Franklin, the spoken word bright, the rest dim, a thin green underline."""
    f = SANS(size); maxw = W - 520; lines, cur = [], []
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
    im = layer(); d = ImageDraw.Draw(im); lh = size * 1.3; y0 = H - 104 - (len(curp) - 1) * lh
    for li, ln in enumerate(curp):
        x = W / 2 - f.getlength(" ".join(w[0] for w in ln)) / 2
        for w, w0, w1 in ln:
            on = ease(seg(t, w0 - 0.04, w0 + 0.1)); ww = f.getlength(w)
            c = tuple(int(165 + (WHITE[i] - 165) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w1 + 0.05)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.35)))
            if u > 0: d.line([(x, y0 + li * lh + 10), (x + ww * u, y0 + li * lh + 10)], fill=GREEN + (int(235 * k),), width=3)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.3, W, H], fill=(0, 0, 0, int(105 * k)))
    band = band.filter(ImageFilter.GaussianBlur(30)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Name label as a passport data page strip: paper plate, SURNAME / Given names style, role in Courier."""
    L = min(dur, 5.0); k = ease(seg(t, 0.0, 0.5)) * (1 - inout(seg(t, L - 0.45, L)))
    if k <= 0: return layer()
    fN = SER(52); fR = MONO(22); fS = MONO(18); fL = MONO(14)
    wN = max(fN.getlength(nm), tw(role.upper(), fR, 2) if role else 0, tw(where.upper(), fS, 1) if where else 0) + 90
    hN = 150 + (26 if where else 0); pl = paper(wN, hN, seed=len(nm) % 5)
    d = ImageDraw.Draw(pl); tdraw(d, 40, 30, "NAME / NOM", fL, MUTE + (255,), 2)
    tx = Image.new("RGBA", pl.size, (0, 0, 0, 0)); ImageDraw.Draw(tx).text((38, 86), nm, font=fN, fill=INK + (255,), anchor="ls")
    pl.alpha_composite(tx)
    if role: tdraw(d, 40, 122, role.upper(), fR, GREEN + (int(255 * ease(seg(t, 0.4, 0.9))),), 2)
    if where: tdraw(d, 40, 150, where.upper(), fS, MUTE + (255,), 1)
    im = layer(); x0 = int(110 - (1 - ease(seg(t, 0, 0.5))) * 50); y0 = 130
    im.alpha_composite(pl, (x0, y0))
    return fade(shade(im, 18, 0.55), k)


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl", code=None):
    """Lower headline: Courier kicker, big Fraunces headline stamped in, passport MRZ line growing under it."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.66 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 140, H - 176
    f = SER(124)
    while f.getlength(headline) > W - 280: f = SER(f.size - 6)
    hw = f.getlength(headline)
    tdraw(d, x, y - f.size - 26, kicker.upper(), MONO(26), GREEN + (int(255 * ease(seg(t, 0.1, 0.5))),), 3)
    tx = layer(); ImageDraw.Draw(tx).text((x - 4, y), headline, font=f, fill=WHITE + (255,), anchor="ls")
    im.alpha_composite(ink(tx, seg(t, 0.15, 0.95), seed=len(headline)))
    mrz(d, x, y + 52, max(hw, 620) * ease(seg(t, 0.3, 1.1)), 0.9, code or "P<SDNABDALLA<<YASEEN")
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def number(t, dur, value, label, sub=""):
    """A figure printed big in Fraunces, rolling then stamped; Courier label over a gilt double rule."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.68 * k)
    f = NUM(250)
    while f.getlength(value, features=LN) > W - 360: f = NUM(f.size - 10)
    im = layer(); d = ImageDraw.Draw(im)
    tx = layer(); ImageDraw.Draw(tx).text((W / 2, H / 2 + 60), _roll(value, ease(seg(t, 0.05, 0.85))), font=f, fill=WHITE + (255,), anchor="ms", features=LN)
    im.alpha_composite(ink(tx, seg(t, 0.0, 0.8), seed=7))
    g = ease(seg(t, 0.3, 0.9)); rule(d, W / 2 - 280 * g, W / 2 + 280 * g, H / 2 + 100, g)
    tdraw(d, W / 2, H / 2 + 166, label.upper(), MONO(32), GREEN + (int(255 * ease(seg(t, 0.4, 0.9))),), 3, "c")
    if sub: tdraw(d, W / 2, H / 2 + 208, sub.upper(), MONO(22), (200, 196, 186) + (int(235 * ease(seg(t, 0.9, 1.4))),), 2, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate: a passport page turns in (paper plate slides up), 'PAGE 03' in Courier, title stamped in ink."""
    k = life(t, dur, 0.55, 0.5); out = scrim(0.82 * k); fo = 1 - inout(seg(t, dur - 0.5, dur))
    fT = SER(130)
    while fT.getlength(ttl) > 1300: fT = SER(fT.size - 6)
    pw, ph = max(1000, int(fT.getlength(ttl)) + 220), 440; pl = paper(pw, ph, seed=int(num) % 5 if num.isdigit() else 1)
    d = ImageDraw.Draw(pl)
    tdraw(d, 70, 78, f"PAGE {num}", MONO(28), GREEN + (255,), 4); tdraw(d, pw - 70, 78, "TWO PASSPORTS", MONO(22), MUTE + (255,), 3, "r")
    rule(d, 70, pw - 70, 102, 1)
    tx = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); ImageDraw.Draw(tx).text((pw / 2, 290), ttl, font=fT, fill=INK + (255,), anchor="ms")
    big = layer(); big.alpha_composite(tx, (0, 0)); inked = ink(big, seg(t, 0.35, 1.2), seed=3).crop((0, 0, pw, ph))
    pl.alpha_composite(inked)
    mz = ImageDraw.Draw(pl); mrz(mz, 70, ph - 44, (pw - 140) * ease(seg(t, 0.5, 1.4)), 1, "P<SDNABDALLA<<YASEEN<<<<<<USA", MUTE, 22)
    im = layer(); g = ease(seg(t, 0, 0.7)); im.alpha_composite(pl, (int(W / 2 - pw / 2), int(H / 2 - ph / 2 + (1 - g) * 120)))
    out.alpha_composite(fade(shade(im, 30, 0.6), fo * g)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.55 * k); im = layer(); d = ImageDraw.Draw(im)
    f = SER(118); w = f.getlength(text)
    tx = layer(); ImageDraw.Draw(tx).text((W / 2 - w / 2, H / 2 + 40), text, font=f, fill=WHITE + (255,), anchor="ls")
    im.alpha_composite(ink(tx, seg(t, 0.05, 0.9)))
    if sub: tdraw(d, W / 2, H / 2 + 112, sub.upper(), MONO(26), GREEN + (int(240 * ease(seg(t, 0.5, 1.0))),), 3, "c")
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=112):
    """Statement: Fraunces lines stamped in one by one; the last line in stamp green."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.72 * k)
    f = SER(size)
    for ln in lines:
        while f.getlength(ln) > W - 260: f = SER(f.size - 6)
    im = layer(); d = ImageDraw.Draw(im); lh = f.size * 1.15; y = H / 2 - (len(lines) - 1) * lh / 2 + f.size * 0.3
    if kicker: tdraw(d, W / 2, y - f.size - 20, kicker.upper(), MONO(26), GILT + (240,), 4, "c")
    for i, ln in enumerate(lines):
        col = (80, 210, 150) if (i == len(lines) - 1 and len(lines) > 1) else WHITE
        ly = layer(); ImageDraw.Draw(ly).text((W / 2, y + i * lh), ln, font=f, fill=col + (255,), anchor="ms")
        im.alpha_composite(ink(ly, seg(t, 0.15 + 0.4 * i, 0.95 + 0.4 * i), seed=i))
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who=""):
    """Quote typed onto a passport page: Instrument Serif italic words settle in, attribution in Courier."""
    out = scrim(0.7 * life(t, dur, 0.5, 0.45)); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = F(IS, 74); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > 1180: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    lh = 88; pw = 1400; ph = len(lines) * lh + 230; pl = paper(pw, ph, seed=4); d = ImageDraw.Draw(pl)
    d.text((60, 130), "“", font=SER(150), fill=GREEN + (255,), anchor="ls")
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); i = 0
    for li, ln in enumerate(lines):
        x = 140
        for wd in ln:
            a = ease(seg(t, 0.3 + i * per, 0.3 + i * per + 0.35))
            d.text((x, 150 + li * lh), wd, font=f, fill=INK + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.3 + n * per, 0.9 + n * per)); yy = ph - 58
        rule(d, 140, 140 + 120 * a, yy - 32, a)
        tdraw(d, 140, yy, who.upper(), MONO(24), GREEN + (int(255 * a),), 2)
    im = layer(); g = ease(seg(t, 0, 0.6)); im.alpha_composite(pl, (int(W / 2 - pw / 2), int(H / 2 - ph / 2 + (1 - g) * 60)))
    out.alpha_composite(fade(shade(im, 28, 0.6), fo * g)); return out


def board(t, dur, kicker, rows, note=""):
    """Record-book page: Courier header, rows printed in; the highlight row in stamp green.
    rows = (label, value, note, highlight)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.6 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(92, int(600 / max(1, n))); pw = 1240; ph = n * rh + 210 + (40 if note else 0)
    pl = paper(pw, ph, seed=n % 5); d = ImageDraw.Draw(pl); x0, x1, x2 = 64, 700, pw - 64
    tdraw(d, x0, 84, kicker.upper(), MONO(28), INK + (255,), 2); rule(d, x0, x2, 106, 1)
    fl = MONO(int(rh * 0.30)); fv = NUM(int(rh * 0.52)); fn = MONO(int(rh * 0.24))
    for i, (a, b, c, hi) in enumerate(rows):
        kr = ease(seg(t, 0.35 + i * 0.25, 0.7 + i * 0.25))
        if kr <= 0: continue
        y = 146 + i * rh + rh * 0.66; col = GREEN if hi else INK
        tdraw(d, x0, y - 4, a.upper(), fl, col + (int(255 * kr),), 1)
        d.text((x1, y + 6), b, font=fv, fill=col + (int(255 * kr),), anchor="ls", features=LN)
        tdraw(d, x2, y - 4, c.upper(), fn, MUTE + (int(255 * kr),), 0, "r")
        d.line([(x0, 146 + (i + 1) * rh), (x2, 146 + (i + 1) * rh)], fill=INK + (int(40 * kr),), width=1)
    if note: tdraw(d, x0, ph - 36, note.upper(), MONO(19), MUTE + (int(255 * ease(seg(t, 0.6 + n * 0.25, 1.1 + n * 0.25))),), 0)
    im = layer(); yy = H / 2 - ph / 2 + (1 - ease(seg(t, 0, 0.55))) * 40; im.alpha_composite(pl, (int(W / 2 - pw / 2), int(yy)))
    out.alpha_composite(fade(shade(im, 26, 0.6), k * fo)); return out


def headline(t, dur, outlet, text, date_=""):
    k = life(t, dur, 0.5, 0.45); out = scrim(0.55 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = SER(68); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > 1060: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    pw = 1220; ph = 200 + len(lines) * 86; pl = paper(pw, ph, seed=len(text) % 5); d = ImageDraw.Draw(pl)
    tdraw(d, 70, 72, outlet.upper(), MONO(26), GREEN + (255,), 3); rule(d, 70, pw - 90, 92, 1)
    if date_: tdraw(d, pw - 90, 72, date_.upper(), MONO(20), MUTE + (255,), 1, "r")
    for i, ln in enumerate(lines):
        a = ease(seg(t, 0.3 + i * 0.25, 0.8 + i * 0.25)); d.text((70, 186 + i * 86), " ".join(ln), font=f, fill=INK + (int(255 * a),), anchor="ls")
    im = layer(); g = ease(seg(t, 0.0, 0.6)); im.alpha_composite(pl, (int(W / 2 - pw / 2), int(H / 2 - ph / 2 + (1 - g) * 50)))
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def stamp(t, dur, text, sub="", col=None):
    """A real passport/visa stamp: double-ruled rounded frame, Courier caps, slightly rotated, inked in.
    Placed upper-right so it never covers a face in the middle."""
    k = life(t, dur, 0.3, 0.45)
    if k <= 0: return layer()
    col = col or (70, 200, 140)
    fT = MONO(40); fS = MONO(22); wT = max(tw(text.upper(), fT, 3), tw(sub.upper(), fS, 1) if sub else 0) + 90
    hT = 150 if sub else 104
    s = layer(); d = ImageDraw.Draw(s); x0 = W - 140 - wT; y0 = 120
    d.rounded_rectangle([x0, y0, x0 + wT, y0 + hT], 18, outline=col + (255,), width=5)
    d.rounded_rectangle([x0 + 10, y0 + 10, x0 + wT - 10, y0 + hT - 10], 12, outline=col + (200,), width=2)
    tdraw(d, x0 + wT / 2, y0 + 70, text.upper(), fT, col + (255,), 3, "c")
    if sub: tdraw(d, x0 + wT / 2, y0 + 112, sub.upper(), fS, col + (235,), 1, "c")
    s = s.rotate(-4, resample=Image.BICUBIC, center=(x0 + wT / 2, y0 + hT / 2))
    g = seg(t, 0.0, 0.45); sc = 1.0 + 0.08 * (1 - ease(g))
    if sc > 1.001:
        cx, cy = x0 + wT / 2, y0 + hT / 2; big = s.resize((int(W * sc), int(H * sc)), Image.BICUBIC)
        s = big.crop((int(cx * sc - cx), int(cy * sc - cy), int(cx * sc - cx) + W, int(cy * sc - cy) + H))
    return fade(shade(ink(s, seg(t, 0.0, 0.55), seed=5), 6, 0.5), k)


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = MONO(18); txt = text.upper(); w = tw(txt, f, 0)
    tdraw(d, W - 64 - w, H - 48, txt, f, WHITE + (int(195 * a),), 0)
    d.line([(W - 64 - w, H - 70), (W - 64 - w + 40, H - 70)], fill=GREEN + (int(220 * a),), width=2)
    return shade(im, 5, 0.6)


def h2h(t, dur, kicker, a_name, b_name, rows, note=""):
    """Two-column record page (e.g. the record book vs his bio). rows = (label, a, b, 'a'|'b'|'')."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.66 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = 86; pw = 1300; ph = n * rh + 240 + (36 if note else 0)
    pl = paper(pw, ph, seed=3); d = ImageDraw.Draw(pl); xm, xa, xb = 64, 760, 1080
    tdraw(d, xm, 84, kicker.upper(), MONO(28), INK + (255,), 2); rule(d, xm, pw - 64, 106, 1)
    tdraw(d, xa, 168, a_name.upper(), MONO(24), INK + (255,), 1, "c"); tdraw(d, xb, 168, b_name.upper(), MONO(24), INK + (255,), 1, "c")
    fv = NUM(44); fl = SANS(30)
    for i, (m, a_, b_, win) in enumerate(rows):
        kr = ease(seg(t, 0.4 + i * 0.3, 0.75 + i * 0.3))
        if kr <= 0: continue
        y = 200 + i * rh + rh * 0.62
        d.text((xm, y), m, font=fl, fill=INK + (int(255 * kr),), anchor="ls")
        d.text((xa, y + 4), a_, font=fv, fill=(GREEN if win == "a" else INK) + (int(255 * kr),), anchor="ms", features=LN)
        d.text((xb, y + 4), b_, font=fv, fill=(GREEN if win == "b" else INK) + (int(255 * kr),), anchor="ms", features=LN)
        d.line([(xm, 200 + (i + 1) * rh), (pw - 64, 200 + (i + 1) * rh)], fill=INK + (int(40 * kr),), width=1)
    if note: tdraw(d, xm, ph - 34, note.upper(), MONO(19), MUTE + (255,), 0)
    im = layer(); yy = H / 2 - ph / 2 + (1 - ease(seg(t, 0, 0.55))) * 40; im.alpha_composite(pl, (int(W / 2 - pw / 2), int(yy)))
    out.alpha_composite(fade(shade(im, 26, 0.6), k * fo)); return out


def bio(t, dur, handle, line1, line2="", strike=True):
    """His Instagram bio line reproduced as text on a phone-width card (not a screenshot), then a green ink
    'NOT RATIFIED' strike through the claim."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.62 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    pw, ph = 900, 360; pl = paper(pw, ph, seed=1); d = ImageDraw.Draw(pl)
    tdraw(d, 60, 76, handle, MONO(28), INK + (255,), 0); rule(d, 60, pw - 60, 96, 1)
    tdraw(d, 60, 128, "BIO", MONO(16), MUTE + (255,), 3)
    f1 = SANS(46)
    while f1.getlength(line1) > pw - 120: f1 = SANS(f1.size - 2)
    a1 = ease(seg(t, 0.3, 0.8)); d.text((60, 200), line1, font=f1, fill=INK + (int(255 * a1),), anchor="ls")
    if line2: d.text((60, 262), line2, font=SANS(34), fill=MUTE + (int(255 * ease(seg(t, 0.6, 1.0))),), anchor="ls")
    im = layer(); g = ease(seg(t, 0, 0.55)); px, py = int(W / 2 - pw / 2), int(H / 2 - ph / 2 + (1 - g) * 50)
    im.alpha_composite(pl, (px, py))
    if strike:
        s = seg(t, 1.6, 2.2); dd = ImageDraw.Draw(im); f1 = SANS(46)
        while f1.getlength(line1) > pw - 120: f1 = SANS(f1.size - 2)
        lw = f1.getlength(line1)
        if s > 0: dd.line([(px + 56, py + 186), (px + 56 + (lw + 10) * ease(s), py + 180)], fill=(0, 140, 90, 255), width=7)
        st = stamp(t - 2.0, dur - 2.0, "Not ratified", "USATF Rule 261", (0, 140, 90)) if t > 2.0 else layer()
        im.alpha_composite(st)
    out.alpha_composite(fade(shade(im, 26, 0.6), k * fo)); return out


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, headline=headline, h2h=h2h, bio=bio)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    ws = [(w, 0.28 * i, 0.28 * i + 0.24) for i, w in enumerate("I'm the American record holder. What do I care what a federation says?".split())]
    tests = [("subs", 6, ("subs", ws), 2.4), ("iname", 6, ("iname", "Yaseen Abdalla", "Runs for Sudan · born in the USA", "Running Effect podcast, 2026"), 0.9),
             ("title", 4, ("title", "Valencia Half Marathon · Oct 25, 2026", "59:12"), 1.2),
             ("number", 4, ("number", "59:17", "the American record", "Conner Mantz · Houston · Jan 2025"), 2.4),
             ("chapter", 4, ("chapter", "02", "Two Passports"), 1.5), ("wipe", 4, ("wipe", ["Pick a flag.", "Stand on it."], ""), 2.6),
             ("h2h", 6, ("h2h", "Half marathon · who holds it", "His bio", "Record book", [("Holder", "Yaseen", "Mantz", "b"), ("Time", "59:12", "59:17", ""), ("Country", "Sudan", "USA", "b")], "USATF Rule 261.1(a)"), 4.5),
             ("quote", 5, ("quote", "I was just not good enough.", "Yaseen Abdalla, on Team USA"), 3.5),
             ("stamp", 4, ("stamp", "Not ratified", "USATF Rule 261"), 1.5),
             ("bio", 5, ("bio", "@yaseen.abdalla", "Half Marathon American Record (59:12)", "Coaching · link below"), 4.0),
             ("board", 6, ("board", "Valencia Marathon · Dec 6 · the field", [("Kenenisa Bekele", "2:01:41", "age 44", 0), ("Birhanu Legese", "2:02:48", "", 0), ("Alexander Mutiso", "2:03:11", "", 0), ("Yaseen Abdalla", "2:11:41", "bib 97", 1)], "Kejelcha and Korir out"), 4.0)]
    for nm, dur, spec, at in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
