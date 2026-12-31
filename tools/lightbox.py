"""LIGHTBOX: visual identity for the Jordan Hasay video (7 Dec 2026).

Built from the story: a prodigy whose career was decided by her body (heel stress reaction, calcaneal fracture,
two of three hamstring tendons torn) and by her mother (who died in Nov 2016; "To Be A Shining Star" written on
the inside of her shoe at Chicago 2017). Two surfaces: the radiology lightbox and the mother's handwriting.
  - type: Instrument Serif (headlines, big numbers, quotes in italic), IBM Plex Mono for film-edge labels and data,
    Libre Franklin for subtitles. No Inter/Anton/Bebas/Syne, no pills, no glass boxes, no yellow numbers.
  - palette: film black (cold blue-black), lightbox white-cyan glow, grease-pencil vermilion for injuries and
    circled facts, warm star gold only for her mother's moments.
  - motifs: every card switches on like a fluorescent lightbox (two quick flickers, then steady), film-edge
    printing (frame numbers, film ID, date) runs along the top and bottom of cards, injuries get a hand-drawn
    grease-pencil circle with a note, her mother's lines draw in gold with a small four-point star.
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern).
"""
import math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
IS_, ISI_, PM_, PMS_, LF_ = (f"{FD}/InstrumentSerif-Regular.ttf", f"{FD}/InstrumentSerif-Italic.ttf", f"{FD}/IBMPlexMono-Medium.ttf",
                             f"{FD}/IBMPlexMono-SemiBold.ttf", f"{FD}/LibreFranklin-SemiBold.ttf")
FILM = (6, 10, 16); GLOW = (206, 228, 240); ICE = (150, 190, 212); BONE = (238, 242, 244); DIM = (120, 138, 150)
PENCIL = (236, 86, 46); GOLD = (232, 192, 112)


@lru_cache(256)
def _font(path, size): return ImageFont.truetype(path, int(size))
def SER(s): return _font(IS_, s)
def ITA(s): return _font(ISI_, s)
def MONO(s, bold=False): return _font(PMS_ if bold else PM_, s)
def SANS(s): return _font(LF_, s)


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
    out.alpha_composite(dk, (0, 4)); out.alpha_composite(im); return out


def flick(t, t0=0.0):
    """Fluorescent tube start: off, quick blink, dip, then steady."""
    x = t - t0
    if x < 0: return 0.0
    if x < 0.05: return 0.55
    if x < 0.10: return 0.08
    if x < 0.17: return 0.85
    if x < 0.22: return 0.35
    return min(1.0, 0.85 + (x - 0.22) * 1.5)


def _wrap(words, f, maxw):
    lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > maxw: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    return lines


def _reveal(im, k, soft=0.18):
    if k >= 1: return im
    if k <= 0: return layer()
    bb = im.getbbox()
    if not bb: return im
    x0, _, x1, _ = bb; a = np.asarray(im.split()[3], np.float32).copy()
    xx = (np.arange(W, dtype=np.float32) - x0) / max(1, x1 - x0)
    f = np.clip((ease(k) * (1 + soft) - xx) / soft, 0, 1)
    o = im.copy(); o.putalpha(Image.fromarray((a * f[None, :]).astype(np.uint8), "L")); return o


@lru_cache(8)
def _grain(seed=3):
    rng = np.random.default_rng(seed); g = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    return Image.fromarray(np.clip(128 + g * 10, 0, 255).astype(np.uint8), "L").resize((W, H), Image.BILINEAR)


def scrim(a, where="full", t=0.0, box=None, lamp=1.0):
    """Film-black scrim. box=(x0,y0,x1,y1): a lightbox panel that glows cold behind the content."""
    if a <= 0: return layer()
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = FILM
    y = np.arange(H, dtype=np.float32)[:, None]; x = np.arange(W, dtype=np.float32)[None, :]
    if where == "full":
        v = 0.86 + 0.14 * np.clip(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2, 0, 1)
        g[..., 3] = np.clip(255 * a * v, 0, 255).astype(np.uint8)
    elif where == "bottom":
        ramp = np.clip((y - H * 0.42) / (H * 0.58), 0, 1) ** 1.25; g[..., 3] = np.broadcast_to(255 * a * ramp, (H, W)).astype(np.uint8)
    elif where == "left":
        ramp = np.clip(1 - x / (W * 0.62), 0, 1) ** 1.2; g[..., 3] = np.broadcast_to(255 * a * ramp, (H, W)).astype(np.uint8)
    im = Image.fromarray(g, "RGBA")
    if box and lamp > 0:
        x0, y0, x1, y1 = box; gl = layer(); d = ImageDraw.Draw(gl)
        d.rectangle([x0, y0, x1, y1], fill=GLOW + (int(70 * lamp * a),))
        gl = gl.filter(ImageFilter.GaussianBlur(70)); im.alpha_composite(gl)
        p = layer(); dp = ImageDraw.Draw(p); dp.rectangle([x0, y0, x1, y1], fill=(24, 34, 44, int(150 * lamp * a)), outline=GLOW + (int(120 * lamp * a),), width=2)
        im.alpha_composite(p)
    return im


def edge(d, x0, x1, y, a, film="", frame=0, col=ICE):
    """Film-edge printing: small mono frame numbers and a film ID with little sprocket bars."""
    if a <= 0: return
    f = MONO(15); c = col + (int(200 * a),); x = x0
    while x < x1 - 20:
        d.rectangle([x, y - 9, x + 14, y - 1], outline=c, width=1); x += 56
    if film: tdraw(d, x0 + 8, y + 22, film.upper(), f, c, 3)
    if frame: tdraw(d, x1 - 8, y + 22, f"{frame:02d}A  ▶", f, c, 3, "r")


def pencil_ring(d, cx, cy, rx, ry, k, col=PENCIL, seed=1, width=6):
    """Hand-drawn grease-pencil ellipse, drawn on over k in [0,1], slightly overshooting like a real stroke."""
    if k <= 0: return
    rng = np.random.default_rng(seed); n = 90; tot = 1.12 * ease(k)
    ph = rng.uniform(0, 2 * math.pi); pts = []
    for i in range(int(n * tot) + 1):
        u = i / n; ang = ph + u * 2 * math.pi
        wob = 1 + 0.035 * math.sin(u * 7 + seed) + 0.02 * math.sin(u * 13)
        r_ = 1 + 0.06 * u
        pts.append((cx + rx * wob * r_ * math.cos(ang), cy + ry * wob * math.sin(ang)))
    if len(pts) > 1: d.line(pts, fill=col + (235,), width=width, joint="curve")


def star(d, cx, cy, r, a, col=GOLD):
    if a <= 0: return
    pts = []
    for i in range(8):
        ang = -math.pi / 2 + i * math.pi / 4; rr = r if i % 2 == 0 else r * 0.28
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col + (int(255 * a),))


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=44):
    """Interview subtitles: Libre Franklin, spoken word bone-white, rest dim, a thin ice underline on the word."""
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
    im = layer(); d = ImageDraw.Draw(im); lh = size * 1.34; y0 = H - 100 - (len(curp) - 1) * lh
    for li, ln in enumerate(curp):
        x = W / 2 - f.getlength(" ".join(w[0] for w in ln)) / 2
        for w, w0, w1 in ln:
            on = ease(seg(t, w0 - 0.04, w0 + 0.1))
            c = tuple(int(DIM[i] + (BONE[i] - DIM[i]) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w0 + 0.08)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.3)))
            if u > 0: d.line([(x, y0 + li * lh + 11), (x + f.getlength(w), y0 + li * lh + 11)], fill=ICE + (int(210 * k * u),), width=2)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.4, W, H], fill=(0, 0, 0, int(115 * k)))
    band = band.filter(ImageFilter.GaussianBlur(34)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Name card, lower left: a film label (SURNAME, FIRST in mono) above the name in Instrument Serif, ice rule."""
    L = min(dur, 5.0); k = 1 - inout(seg(t, L - 0.45, L))
    if k <= 0: return layer()
    im = layer(); d = ImageDraw.Draw(im); x, y = 130, H - 190
    fN = SER(96)
    while fN.getlength(nm) > 1100: fN = SER(fN.size - 4)
    wN = fN.getlength(nm); lab = nm.split()[-1].upper() + ", " + " ".join(nm.split()[:-1]).upper() if " " in nm else nm.upper()
    if where: lab += "   ·   " + where.upper()
    fl = flick(t, 0.0)
    tdraw(d, x, y - 100, lab, MONO(17), ICE + (int(230 * fl),), 3)
    nl = layer(); ImageDraw.Draw(nl).text((x - 2, y), nm, font=fN, fill=BONE + (255,), anchor="ls"); im.alpha_composite(_reveal(nl, seg(t, 0.1, 0.8)))
    g = ease(seg(t, 0.3, 1.0)); d.line([(x, y + 24), (x + max(wN, 420) * g, y + 24)], fill=ICE + (200,), width=2)
    if role: tdraw(d, x, y + 68, role, SANS(28), BONE + (int(230 * ease(seg(t, 0.45, 0.9))),), 0)
    out = scrim(0.80 * k, "bottom"); out.alpha_composite(fade(shade(im, 16, 0.65), k)); return out


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl", code=None):
    """Place/time title, lower left: film-edge kicker, Instrument Serif headline."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.86 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 130, H - 160
    f = SER(132)
    while f.getlength(headline) > W - 260: f = SER(f.size - 6)
    hw = f.getlength(headline); fl = flick(t, 0.05)
    tdraw(d, x, y - f.size * 0.86 - 14, kicker.upper(), MONO(20), ICE + (int(240 * fl),), 3)
    hl = layer(); ImageDraw.Draw(hl).text((x - 4, y), headline, font=f, fill=BONE + (255,), anchor="ls"); im.alpha_composite(_reveal(hl, seg(t, 0.1, 0.85)))
    g = ease(seg(t, 0.3, 1.1)); d.line([(x, y + 30), (x + max(hw, 620) * g, y + 30)], fill=ICE + (190,), width=2)
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def number(t, dur, value, label, sub="", scale=None, tone="ice"):
    """A big number on a lit film panel. tone 'ice' (neutral), 'pencil' (an injury / a loss), 'gold' (for her mom)."""
    k = life(t, dur, 0.3, 0.45); fl = flick(t, 0.0)
    f = SER(300)
    while f.getlength(value) > W - 520: f = SER(f.size - 10)
    vw = f.getlength(value); bx = (W / 2 - vw / 2 - 120, H / 2 - 260, W / 2 + vw / 2 + 120, H / 2 + 250)
    out = scrim(0.82 * k, box=bx, lamp=fl)
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2 + 70
    col = {"ice": BONE, "pencil": PENCIL, "gold": GOLD}.get(tone, BONE)
    d.text((W / 2, cy), value, font=f, fill=col + (int(255 * min(1, fl * 1.1)),), anchor="ms")
    edge(d, bx[0] + 20, bx[2] - 20, bx[1] + 34, fl * 0.9, "", 0)
    tdraw(d, W / 2, cy + 100, label.upper(), MONO(26, True), BONE + (int(255 * ease(seg(t, 0.35, 0.8))),), 5, "c")
    if sub: tdraw(d, W / 2, cy + 148, sub, ITA(40), (GOLD if tone == "gold" else ICE) + (int(240 * ease(seg(t, 0.8, 1.3))),), 0, "c")
    if tone == "gold": star(d, bx[2] - 46, bx[1] + 56, 18, ease(seg(t, 0.5, 1.0)))
    if tone == "pencil": pencil_ring(d, W / 2, cy - f.size * 0.33, vw / 2 + 70, f.size * 0.52, seg(t, 0.5, 1.2), seed=len(value))
    out.alpha_composite(fade(shade(im, 18), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate: a film sheet clipped to the lightbox, switching on; film number + Instrument Serif title."""
    k = life(t, dur, 0.25, 0.5); fl = flick(t, 0.0); fo = 1 - inout(seg(t, dur - 0.5, dur))
    bx = (300, 210, W - 300, H - 210)
    out = scrim(0.95 * k, box=bx, lamp=fl)
    im = layer(); d = ImageDraw.Draw(im)
    for cx in (W / 2 - 300, W / 2 + 300):   # film clips
        d.rectangle([cx - 46, bx[1] - 22, cx + 46, bx[1] + 18], fill=(58, 66, 74, int(255 * k)), outline=(120, 132, 140, int(255 * k)), width=2)
    edge(d, bx[0] + 30, bx[2] - 30, bx[1] + 50, fl, f"HASAY · FILM {num}", int(num) if str(num).isdigit() else 0)
    edge(d, bx[0] + 30, bx[2] - 30, bx[3] - 62, fl * 0.7, "", 0)
    fT = SER(150)
    while fT.getlength(ttl) > bx[2] - bx[0] - 160: fT = SER(fT.size - 6)
    tl = layer(); ImageDraw.Draw(tl).text((W / 2, H / 2 + 60), ttl, font=fT, fill=BONE + (255,), anchor="ms"); im.alpha_composite(_reveal(tl, seg(t, 0.3, 1.1)))
    out.alpha_composite(fade(shade(im, 18, 0.5), fo)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.55 * k); im = layer(); d = ImageDraw.Draw(im)
    f = SER(124); tl = layer(); ImageDraw.Draw(tl).text((W / 2, H / 2 + 40), text, font=f, fill=BONE + (255,), anchor="ms")
    im.alpha_composite(_reveal(tl, seg(t, 0.05, 0.8)))
    if sub: tdraw(d, W / 2, H / 2 + 112, sub.upper(), MONO(22), ICE + (int(240 * flick(t, 0.4)),), 4, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=120, last="pencil"):
    """Statement in Instrument Serif; the last line in grease-pencil vermilion (or gold for her mom, or bone)."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.78 * k)
    f = SER(size)
    for ln in lines:
        while f.getlength(ln) > W - 260: f = SER(f.size - 6)
    im = layer(); d = ImageDraw.Draw(im); lh = f.size * 1.08; y = H / 2 - (len(lines) - 1) * lh / 2 + f.size * 0.3
    if kicker: tdraw(d, W / 2, y - f.size - 10, kicker.upper(), MONO(20), ICE + (int(230 * flick(t, 0.05)),), 4, "c")
    for i, ln in enumerate(lines):
        kk = seg(t, 0.1 + 0.45 * i, 0.8 + 0.45 * i)
        col = BONE
        if i == len(lines) - 1 and len(lines) > 1: col = {"pencil": PENCIL, "gold": GOLD}.get(last, BONE)
        fnt = ITA(f.size) if (i == len(lines) - 1 and len(lines) > 1) else f
        tl = layer(); ImageDraw.Draw(tl).text((W / 2, y + i * lh), ln, font=fnt, fill=col + (255,), anchor="ms"); im.alpha_composite(_reveal(tl, kk))
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who="", tone="ice"):
    """On-screen quote: Instrument Serif italic words settling in. tone 'gold' for her mother's moments."""
    out = scrim(0.78 * life(t, dur, 0.5, 0.45)); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = ITA(80); words = text.split(); lines = _wrap(words, f, 1300)
    lh = 96; bh = len(lines) * lh; x0 = 300; y0 = H / 2 - bh / 2 + 56
    im = layer(); d = ImageDraw.Draw(im); col = GOLD if tone == "gold" else ICE
    d.text((x0 - 90, y0 + 30), "“", font=SER(220), fill=col + (int(200 * ease(seg(t, 0, 0.5))),), anchor="ls")
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); i = 0
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            a = ease(seg(t, 0.25 + i * per, 0.25 + i * per + 0.4)); dy = (1 - a) * 10
            d.text((x, y0 + li * lh + dy), wd, font=f, fill=BONE + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.25 + n * per, 0.85 + n * per)); yy = y0 + bh + 26
        d.line([(x0, yy - 8), (x0 + 60 * a, yy - 8)], fill=col + (int(255 * a),), width=2)
        tdraw(d, x0 + 80, yy, who.upper(), MONO(20), col + (int(255 * a),), 3)
    out.alpha_composite(fade(shade(im, 18, 0.6), fo)); return out


def insole(t, dur, text, sub=""):
    """Her mother's words, handwritten in gold on the dark, a four-point star, drawn on left to right."""
    k = life(t, dur, 0.5, 0.6); out = scrim(0.80 * k); fo = 1 - inout(seg(t, dur - 0.6, dur))
    f = ITA(150)
    while f.getlength(text) > W - 300: f = ITA(f.size - 6)
    im = layer(); d = ImageDraw.Draw(im)
    gl = layer(); ImageDraw.Draw(gl).text((W / 2, H / 2 + 40), text, font=f, fill=GOLD + (255,), anchor="ms")
    glow = gl.filter(ImageFilter.GaussianBlur(26)); glow.putalpha(glow.split()[3].point(lambda v: int(v * 0.5)))
    im.alpha_composite(_reveal(glow, seg(t, 0.2, 2.0), 0.3)); im.alpha_composite(_reveal(gl, seg(t, 0.2, 2.0), 0.12))
    tw_ = f.getlength(text); star(d, W / 2 + tw_ / 2 + 50, H / 2 - f.size * 0.45, 22, ease(seg(t, 1.8, 2.3)))
    if sub: tdraw(d, W / 2, H / 2 + 150, sub.upper(), MONO(20), ICE + (int(230 * ease(seg(t, 1.4, 2.0))),), 4, "c")
    out.alpha_composite(fade(shade(im, 14, 0.5), fo)); return out


def stamp(t, dur, text, sub="", col=None):
    """Grease-pencil note, upper right: the words written in italic and circled. col 'gold' for her mom."""
    k = life(t, dur, 0.3, 0.45)
    if k <= 0: return layer()
    c = GOLD if col == "gold" else PENCIL
    s = layer(); d = ImageDraw.Draw(s); f = ITA(84); w = f.getlength(text); cx = W - 150 - w / 2; cy = 170
    bk = layer(); ImageDraw.Draw(bk).ellipse([cx - w / 2 - 90, cy - 110, cx + w / 2 + 90, cy + 150], fill=FILM + (int(150 * k),)); s.alpha_composite(bk.filter(ImageFilter.GaussianBlur(40)))
    tl = layer(); ImageDraw.Draw(tl).text((cx, cy + 22), text, font=f, fill=c + (255,), anchor="ms"); s.alpha_composite(_reveal(tl, seg(t, 0.05, 0.55)))
    pencil_ring(d, cx, cy, w / 2 + 50, 70, seg(t, 0.35, 0.95), c, seed=len(text), width=6)
    if sub: tdraw(d, cx, cy + 120, sub.upper(), MONO(18), BONE + (int(230 * ease(seg(t, 0.7, 1.1))),), 3, "c")
    return fade(shade(s, 12, 0.7), k)


def mark(t, dur, x, y, rx, ry, note="", side="r"):
    """Grease-pencil ring around a point in the picture (a heel, a runner) with a short italic note."""
    k = life(t, dur, 0.2, 0.45)
    if k <= 0: return layer()
    s = layer(); d = ImageDraw.Draw(s)
    pencil_ring(d, x, y, rx, ry, seg(t, 0.05, 0.7), seed=int(x) % 17)
    if note:
        f = ITA(58); nx = x + rx + 40 if side == "r" else x - rx - 40 - f.getlength(note)
        tl = layer(); ImageDraw.Draw(tl).text((nx, y + 18), note, font=f, fill=PENCIL + (255,), anchor="ls"); s.alpha_composite(_reveal(tl, seg(t, 0.5, 1.0)))
    return fade(shade(s, 10, 0.75), k)


def board(t, dur, kicker, rows, note="", cols=("", "", "")):
    """Results on a lit film panel: rows (left, right, hi[, tone]) in Plex Mono, the highlighted row bone with a pencil tick."""
    k = life(t, dur, 0.3, 0.45); fl = flick(t, 0.0); n = len(rows); rh = 84
    top = H / 2 - n * rh / 2 + 10; bx = (330, top - 150, W - 330, top + n * rh + 90)
    out = scrim(0.86 * k, box=bx, lamp=fl); im = layer(); d = ImageDraw.Draw(im)
    tdraw(d, W / 2, top - 70, kicker.upper(), MONO(22), ICE + (int(240 * fl),), 4, "c")
    x0, x2 = bx[0] + 90, bx[2] - 90
    for i, r in enumerate(rows):
        left, right, hi = r[:3]; kr = ease(seg(t, 0.3 + 0.22 * i, 0.7 + 0.22 * i)); y = top + (i + 1) * rh - 20
        c = (BONE if hi else DIM) + (int(255 * kr),)
        if len(r) > 3 and r[3] == "pencil": c = PENCIL + (int(255 * kr),)
        if len(r) > 3 and r[3] == "gold": c = GOLD + (int(255 * kr),)
        tdraw(d, x0, y, left, MONO(36, bool(hi)), c, 0); tdraw(d, x2, y, right, MONO(36, bool(hi)), c, 0, "r")
        d.line([(x0, y + 22), (x2, y + 22)], fill=ICE + (int(50 * kr),), width=1)
    if note: tdraw(d, W / 2, bx[3] + 60, note, ITA(38), ICE + (int(230 * ease(seg(t, 0.4 + 0.22 * n, 0.9 + 0.22 * n))),), 0, "c")
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = MONO(15); w = tw(text, f, 1)
    tdraw(d, W - 64 - w, H - 46, text, f, BONE + (int(200 * a),), 1)
    d.rectangle([W - 64 - w - 22, H - 56, W - 64 - w - 12, H - 49], outline=ICE + (int(230 * a),), width=1)
    return shade(im, 5, 0.6)


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, insole=insole, mark=mark)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bgs = [Image.open(p).convert("RGBA").resize((W, H)) for p in sys.argv[2:]]
    tests = [
        ("chapter", 4, ("chapter", "03", "The Fall"), 2.0, 0),
        ("number", 4.5, ("number", "2:20:57", "Chicago Marathon · 2017", "2nd fastest American woman ever", None, "ice"), 2.4, 1),
        ("number_pencil", 4.5, ("number", "26th", "Olympic Trials · Feb 2020", "17 minutes off her best", None, "pencil"), 2.6, 2),
        ("insole", 5, ("insole", "To Be A Shining Star", "written inside her shoe · Chicago 2017"), 3.6, 1),
        ("quote", 5, ("quote", "It's definitely for her. I love her so much. She'll always be with me.", "Jordan Hasay, after Boston 2017", "gold"), 3.8, 0),
        ("iname", 5, ("iname", "Jordan Hasay", "16 years old · Olympic Trials, 2008", "Arroyo Grande HS"), 1.6, 2),
        ("stamp", 3, ("stamp", "heel fracture", "Chicago 2018 · withdrew"), 1.4, 1),
        ("board", 6, ("board", "Olympic Trials marathon · Atlanta 2020", [("1  Aliphine Tuliamuk", "2:27:23", 0), ("2  Molly Seidel", "2:27:31", 0),
                     ("3  Sally Kipyego", "2:28:52", 0), ("26  Jordan Hasay", "2:37:57", 1, "pencil")], "Her last real race."), 4.0, 0),
        ("title", 4, ("title", "Sacramento · July 2008", "Sixteen years old."), 1.6, 2),
        ("wipe", 4, ("wipe", ["Two years before,", "two twenty fifty-seven."], ""), 2.4, 1),
    ]
    for nm, dur, spec, at, bi in tests:
        fr = bgs[min(bi, len(bgs) - 1)].copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.alpha_composite(source(1, 3, "WBZ-TV Boston · April 17, 2017")); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=88)
    print("ok")
