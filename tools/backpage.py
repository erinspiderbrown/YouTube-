"""THE BACK PAGE: visual identity for the Justin Gatlin video (1 Dec 2026).

Built from the story (user, 28 Nov: no Inter/Anton/Bebas, pills, glass boxes, yellow numbers, plain bar tables; every
video gets its own look). This story is about how the media wrote him as the villain ("good vs evil", "black hat,
white hat"), so the look is the sports back page of a newspaper:
  - type: Playfair Display Black / Black Italic (tabloid headline serif) + Libre Franklin (newspaper sans for labels,
    subtitles, agate tables) + Courier Prime (wire-copy datelines, sources)
  - palette: newsprint paper, press ink, and one accent, press red (the red of a tabloid splash), used for one word,
    a rule or an underline, never as a filled pill
  - motifs: newspaper clippings (paper strip with a torn edge and halftone grain) for names and real headlines;
    masthead double rules for chapters; a box-score agate table for comparisons; pull quotes with a big red quote mark;
    headlines that print in line by line under a sliding ink roller. Smooth eases, no slams.
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern / windfile).
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from functools import lru_cache
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
PF, PFI, PFBI = f"{FD}/PlayfairDisplay-Black.ttf", f"{FD}/PlayfairDisplay-BlackItalic.ttf", f"{FD}/PlayfairDisplay-BoldItalic.ttf"
FR, FRX = f"{FD}/LibreFranklin-SemiBold.ttf", f"{FD}/LibreFranklin-ExtraBold.ttf"
CO, COB = f"{FD}/CourierPrime-Regular.ttf", f"{FD}/CourierPrime-Bold.ttf"
INK = (17, 16, 15); PAPER = (238, 234, 224); RED = (205, 38, 34); MUTE = (156, 150, 140); BLACK = (6, 6, 6)


@lru_cache(256)
def F(path, size): return ImageFont.truetype(path, int(size))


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
    out.alpha_composite(dk, (0, 4)); out.alpha_composite(im); return out


def scrim(a, where="full"):
    im = layer()
    if a <= 0: return im
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = INK
    if where == "full": g[..., 3] = int(255 * a)
    else:
        y = np.arange(H, dtype=np.float32); ramp = np.clip((y - H * 0.42) / (H * 0.58), 0, 1) ** 1.3
        g[..., 3] = (255 * a * ramp)[:, None].astype(np.uint8)
    return Image.fromarray(g, "RGBA")


@lru_cache(8)
def _grain(w, h, seed=3):
    """Newsprint: warm paper with fibre noise and a faint halftone dot screen."""
    rng = np.random.default_rng(seed); y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    dots = (np.sin(x * 0.55) * np.sin(y * 0.55) > 0.82).astype(np.float32) * 0.05
    n = rng.normal(0, 1, (h, w)).astype(np.float32) * 0.022
    v = 1 - dots + n
    a = np.stack([PAPER[0] * v, PAPER[1] * v, PAPER[2] * v, np.full_like(v, 255)], -1)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def clipping(w, h, torn="r", seed=1):
    """A newspaper clipping: paper with grain, one torn edge (jagged alpha)."""
    im = _grain(int(w), int(h), seed).copy(); al = np.full((int(h), int(w)), 255, np.uint8)
    rng = np.random.default_rng(seed + 7)
    if "r" in torn:
        edge = (rng.random(int(h)) * 9).astype(int); edge = np.convolve(edge, np.ones(3) / 3, "same").astype(int)
        for yy in range(int(h)): al[yy, int(w) - 1 - edge[yy]:] = 0
    if "b" in torn:
        edge = (rng.random(int(w)) * 8).astype(int)
        for xx in range(int(w)): al[int(h) - 1 - edge[xx]:, xx] = 0
    im.putalpha(Image.fromarray(al)); return im


def roller(im, box, k):
    """Ink roller reveal: content left of the roller shows; a thin red edge rides the roller. k: 0..1."""
    if k >= 1: return im
    x0, y0, x1, y1 = box; xs = x0 + (x1 - x0) * ease(k)
    m = Image.new("L", im.size, 255); ImageDraw.Draw(m).rectangle([xs, y0, x1 + 4, y1], fill=0)
    al = Image.composite(im.split()[3], Image.new("L", im.size, 0), m); im.putalpha(al)
    if 0 < k < 1: ImageDraw.Draw(im).line([(xs, y0), (xs, y1)], fill=RED + (230,), width=4)
    return im


def rules(d, x0, x1, y, a, double=True, col=PAPER):
    d.line([(x0, y), (x1, y)], fill=col + (int(255 * a),), width=3)
    if double: d.line([(x0, y + 8), (x1, y + 8)], fill=col + (int(255 * a),), width=1)


def _roll(final, k):
    digs = [c for c in final if c.isdigit()]
    if not digs or k >= 1: return final
    val = int("".join(digs)); cur = str(int(val * k)).zfill(len(digs)); it = iter(cur)
    return "".join(next(it) if c.isdigit() else c for c in final)


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=46):
    """Interview subtitles: Libre Franklin, spoken word paper-white, the rest dim, a thin red underline under it."""
    f = F(FR, size); maxw = W - 520; lines, cur = [], []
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
            c = tuple(int(200 + (PAPER[i] - 200) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w1 + 0.05)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.35)))
            if u > 0: d.line([(x, y0 + li * lh + 9), (x + ww * u, y0 + li * lh + 9)], fill=RED + (int(230 * k),), width=3)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.3, W, H], fill=(0, 0, 0, int(100 * k)))
    band = band.filter(ImageFilter.GaussianBlur(30)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Name label as a newspaper photo-caption clipping, top-left: torn paper strip slides in, ink name + role."""
    L = min(dur, 5.0); k = ease(seg(t, 0.0, 0.55)) * (1 - inout(seg(t, L - 0.45, L)))
    if k <= 0: return layer()
    fN = F(PF, 58); fR = F(FRX, 20); fS = F(CO, 17)
    wN = max(fN.getlength(nm), tw(role.upper(), fR, 3) if role else 0, tw(where.upper(), fS, 2) if where else 0) + 110
    hN = 150 + (26 if where else 0); clip = clipping(wN, hN, "r", seed=len(nm))
    d = ImageDraw.Draw(clip); x = 40
    d.line([(x, 34), (wN - 50, 34)], fill=INK + (255,), width=3); d.line([(x, 41), (wN - 50, 41)], fill=INK + (255,), width=1)
    d.text((x, 104), nm, font=fN, fill=INK + (255,), anchor="ls")
    if role: tdraw(d, x, 136, role.upper(), fR, RED + (255,), 3)
    if where: tdraw(d, x, 162, where.upper(), fS, (90, 86, 80, 255), 2)
    im = layer(); x0 = 120 - (1 - ease(seg(t, 0, 0.55))) * 60; im.alpha_composite(clip, (int(x0), 150))
    return fade(shade(im, 18, 0.55), k)


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl"):
    """Front-page headline: red Courier dateline, Playfair Black Italic headline printed in by the ink roller."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.7 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 140, H - 170
    f = F(PFI, 150)
    while f.getlength(headline) > W - 280: f = F(PFI, f.size - 6)
    hw = f.getlength(headline)
    rules(d, x, x + max(hw, 600) * ease(seg(t, 0.0, 0.6)), y - f.size - 40, 1)
    tdraw(d, x, y - f.size - 2, kicker.upper(), F(COB, 26), RED + (int(255 * ease(seg(t, 0.1, 0.5))),), 3)
    d.text((x - 4, y), headline, font=f, fill=PAPER + (255,), anchor="ls")
    roller(im, (x - 10, y - f.size * 0.85, x + hw + 14, y + f.size * 0.25), seg(t, 0.25, 1.0))
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def number(t, dur, value, label, sub=""):
    """A figure set like a back-page splash: big Playfair numerals roll in, label in Franklin caps, red rule."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.68 * k)
    f = F(PF, 280)
    while f.getlength(value) > W - 360: f = F(PF, f.size - 10)
    im = layer(); d = ImageDraw.Draw(im)
    d.text((W / 2, H / 2 + 60), _roll(value, ease(seg(t, 0.05, 0.9))), font=f, fill=PAPER + (255,), anchor="ms")
    g = ease(seg(t, 0.3, 0.9)); d.line([(W / 2 - 260 * g, H / 2 + 104), (W / 2 + 260 * g, H / 2 + 104)], fill=RED + (240,), width=5)
    tdraw(d, W / 2, H / 2 + 160, label.upper(), F(FRX, 30), PAPER + (int(250 * ease(seg(t, 0.4, 0.9))),), 4, "c")
    if sub: tdraw(d, W / 2, H / 2 + 204, sub.upper(), F(CO, 20), MUTE + (int(230 * ease(seg(t, 0.9, 1.4))),), 3, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate as a masthead: 'THE BACK PAGE · PART 03' over double rules, title in Playfair Black."""
    k = life(t, dur, 0.55, 0.5); out = scrim(0.86 * k); fo = 1 - inout(seg(t, dur - 0.5, dur))
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2
    fT = F(PF, 200)
    while fT.getlength(ttl) > W - 300: fT = F(PF, fT.size - 8)
    tw_ = fT.getlength(ttl); half = max(tw_ / 2 + 60, 520) * ease(seg(t, 0.0, 0.7))
    rules(d, W / 2 - half, W / 2 + half, cy - 150, 1); d.line([(W / 2 - half, cy + 104), (W / 2 + half, cy + 104)], fill=PAPER + (255,), width=2)
    tdraw(d, W / 2, cy - 176, f"THE BACK PAGE  ·  PART {num}", F(COB, 26), RED + (int(255 * ease(seg(t, 0.2, 0.6))),), 6, "c")
    d.text((W / 2, cy + 62), ttl, font=fT, fill=PAPER + (255,), anchor="ms")
    roller(im, (W / 2 - tw_ / 2 - 10, cy - 120, W / 2 + tw_ / 2 + 12, cy + 90), seg(t, 0.35, 1.15))
    out.alpha_composite(fade(shade(im, 14), fo)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.55 * k); im = layer(); d = ImageDraw.Draw(im)
    f = F(PFI, 132); w = f.getlength(text); d.text((W / 2 - w / 2, H / 2 + 40), text, font=f, fill=PAPER + (255,), anchor="ls")
    roller(im, (W / 2 - w / 2 - 10, H / 2 - 90, W / 2 + w / 2 + 12, H / 2 + 70), seg(t, 0.05, 0.85))
    if sub: tdraw(d, W / 2, H / 2 + 112, sub.upper(), F(COB, 24), RED + (int(240 * ease(seg(t, 0.5, 1.0))),), 4, "c")
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=120):
    """Statement as a stacked headline: Playfair Black Italic lines printed in one by one; last line red."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.72 * k)
    f = F(PFI, size)
    for ln in lines:
        while f.getlength(ln) > W - 260: f = F(PFI, f.size - 6)
    im = layer(); d = ImageDraw.Draw(im); lh = f.size * 1.08; y = H / 2 - (len(lines) - 1) * lh / 2 + f.size * 0.3
    if kicker: tdraw(d, W / 2, y - f.size - 18, kicker.upper(), F(COB, 24), RED + (240,), 4, "c")
    for i, ln in enumerate(lines):
        col = RED if (i == len(lines) - 1 and len(lines) > 1) else PAPER; lw = f.getlength(ln)
        ly = layer(); ImageDraw.Draw(ly).text((W / 2, y + i * lh), ln, font=f, fill=col + (255,), anchor="ms")
        roller(ly, (W / 2 - lw / 2 - 12, y + i * lh - f.size * 0.85, W / 2 + lw / 2 + 12, y + i * lh + f.size * 0.25), seg(t, 0.15 + 0.35 * i, 0.85 + 0.35 * i))
        im.alpha_composite(ly)
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who=""):
    """Pull quote: a big red Playfair quote mark, words settle in, attribution in Franklin caps under a rule."""
    out = scrim(0.72 * life(t, dur, 0.5, 0.45)); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = F(PFBI, 70); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > W - 640: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); im = layer(); d = ImageDraw.Draw(im); lh = 92
    y0 = H / 2 - (len(lines) - 1) * lh / 2 + 24; x0 = 330
    d.text((x0 - 150, y0 + 70), "“", font=F(PF, 300), fill=RED + (int(240 * fo * ease(seg(t, 0, 0.5))),), anchor="ls")
    i = 0
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            a = ease(seg(t, 0.2 + i * per, 0.2 + i * per + 0.35)) * fo
            d.text((x, y0 + li * lh), wd, font=f, fill=PAPER + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.2 + n * per, 0.8 + n * per)) * fo; yy = y0 + len(lines) * lh + 10
        d.line([(x0, yy), (x0 + 90 * a, yy)], fill=RED + (int(255 * a),), width=3)
        tdraw(d, x0, yy + 42, who.upper(), F(FRX, 24), PAPER + (int(230 * a),), 3)
    out.alpha_composite(shade(im, 14)); return out


def board(t, dur, kicker, rows, note=""):
    """Box score (agate table) on newsprint: header in Franklin caps, rows printed in; highlight row in red.
    rows = (label, value, note, highlight)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.6 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(92, int(600 / max(1, n))); pw = 1180; ph = n * rh + 210 + (40 if note else 0)
    paper = clipping(pw, ph, "b", seed=n + 3); d = ImageDraw.Draw(paper); x0, x1, x2 = 60, 640, pw - 60
    rules(d, x0, x2, 46, 1, col=INK); tdraw(d, x0, 104, kicker.upper(), F(FRX, 30), INK + (255,), 3)
    d.line([(x0, 126), (x2, 126)], fill=INK + (255,), width=2)
    fl = F(FRX, int(rh * 0.34)); fv = F(PF, int(rh * 0.6)); fn = F(CO, int(rh * 0.27))
    for i, (a, b, c, hi) in enumerate(rows):
        kr = ease(seg(t, 0.35 + i * 0.25, 0.7 + i * 0.25))
        if kr <= 0: continue
        y = 150 + i * rh + rh * 0.68; col = RED if hi else INK
        tdraw(d, x0, y - 4, a.upper(), fl, col + (int(255 * kr),), 2)
        d.text((x1, y + 6), b, font=fv, fill=col + (int(255 * kr),), anchor="ls")
        tdraw(d, x2, y - 4, c.upper(), fn, (70, 66, 60, int(255 * kr)), 1, "r")
        d.line([(x0, 150 + (i + 1) * rh), (x2, 150 + (i + 1) * rh)], fill=INK + (int(70 * kr),), width=1)
    if note: tdraw(d, x0, ph - 40, note.upper(), F(CO, 18), (90, 86, 80, int(255 * ease(seg(t, 0.6 + n * 0.25, 1.1 + n * 0.25)))), 1)
    im = layer(); yy = H / 2 - ph / 2 + (1 - ease(seg(t, 0, 0.55))) * 40; im.alpha_composite(paper, (int(W / 2 - pw / 2), int(yy)))
    out.alpha_composite(fade(shade(im, 26, 0.6), k * fo)); return out


def headline(t, dur, outlet, text, date_=""):
    """A real headline as a newspaper clipping: outlet masthead small caps, headline in Playfair Black, settles in."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.55 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = F(PF, 76); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > 1060: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    pw = 1220; ph = 220 + len(lines) * 88; paper = clipping(pw, ph, "rb", seed=len(text)); d = ImageDraw.Draw(paper)
    tdraw(d, 70, 74, outlet.upper(), F(FRX, 26), INK + (255,), 5); rules(d, 70, pw - 90, 96, 1, col=INK)
    if date_: tdraw(d, pw - 90, 74, date_.upper(), F(CO, 20), (90, 86, 80, 255), 1, "r")
    for i, ln in enumerate(lines): d.text((70, 196 + i * 88), " ".join(ln), font=f, fill=INK + (255,), anchor="ls")
    g = ease(seg(t, 0.0, 0.7)); rot = (1 - g) * 3.5 - 1.2
    pr = paper.rotate(rot, resample=Image.BICUBIC, expand=True)
    im = layer(); im.alpha_composite(pr, (int(W / 2 - pr.width / 2), int(H / 2 - pr.height / 2 + (1 - g) * 60)))
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def stamp(t, dur, text, sub=""):
    """'FOR THE RECORD' corrections line top-left: Courier red caps over a short rule, date line in paper."""
    k = life(t, dur, 0.35, 0.4); im = layer(); d = ImageDraw.Draw(im)
    tdraw(d, 110, 112, text.upper(), F(COB, 30), RED + (int(255 * k),), 4)
    if sub: tdraw(d, 110, 150, sub.upper(), F(FR, 20), PAPER + (int(235 * k * ease(seg(t, 0.4, 0.9))),), 3)
    d.line([(110, 168), (110 + 520 * ease(seg(t, 0.2, 0.8)), 168)], fill=PAPER + (int(150 * k),), width=2)
    return shade(im, 8, 0.6)


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = F(CO, 18); txt = text.upper(); w = tw(txt, f, 1)
    tdraw(d, W - 64 - w, H - 48, txt, f, PAPER + (int(200 * a),), 1)
    d.line([(W - 64 - w, H - 70), (W - 64 - w + 40, H - 70)], fill=RED + (int(220 * a),), width=2)
    return shade(im, 5, 0.6)


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, headline=headline)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    ws = [(w, 0.28 * i, 0.28 * i + 0.24) for i, w in enumerate("I know you got to have a black hat and a white hat, but guys, come on, man.".split())]
    tests = [("subs", 6, ("subs", ws), 3.0), ("iname", 6, ("iname", "Justin Gatlin", "2017 world 100m champion", "Press conference, London 2017"), 2.2),
             ("title", 4, ("title", "London · August 5, 2017", "9.92"), 2.2),
             ("number", 4, ("number", "4 YEARS", "banned, from 24 to 28", "2006 – 2010"), 2.4),
             ("chapter", 4, ("chapter", "03", "Strike Two"), 2.6), ("wipe", 4, ("wipe", ["Same city.", "Same man.", "No boos."], "London 2012"), 2.6),
             ("board", 6, ("board", "Same sport, different sentences", [("Yohan Blake · 2009", "3 mo", "stimulant", 0), ("Asafa Powell · 2013", "6 mo", "stimulant", 0), ("Tyson Gay · 2013", "1 yr", "steroid", 0), ("Justin Gatlin · 2006", "4 yrs", "testosterone", 1)], "Sources: CAS, USADA, Jamaica Gleaner"), 5.0),
             ("headline", 5, ("headline", "Mail & Guardian", "Usain Bolt wins 100m in clash of good against evil", "Aug 24, 2015"), 2.5),
             ("stamp", 4, ("stamp", "For the record", "Strike two was testosterone"), 2.0),
             ("quote", 5, ("quote", "We created a villain and hero story that created most of this.", "Michael Johnson, BBC, 2017"), 4.5)]
    for nm, dur, spec, at in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
