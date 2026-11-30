"""AKTE (the file): visual identity for the East Germany doping video (30 Nov 2026).

Built from the story, not the house look (user, 28 Nov: no Inter/Anton/Bebas, pills, glass boxes, yellow numbers,
plain bar tables). The story is secret paperwork: a state plan, dose ledgers, Stasi files, a travel bag of theses.
  - type: Fraunces (warm display serif; italic for statements and quotes) + IBM Plex Mono (typewritten file lines,
    dose ledgers, labels) + Archivo Narrow (subtitles only)
  - palette: graphite ink, file-ivory paper, "Turinabol blue" (the little blue pills) as the single accent,
    redaction black; a faded official red only for the CLASSIFIED/VVS line
  - motifs: redaction bars that slide away to reveal the words; typewriter reveal (letters strike in with a carriage
    tick); a manila file tab for chapters ("AKTE 03"); a dose ledger that types in row by row; blue pill dots that
    count out a dose; a thin paper card with punched binder holes instead of a box
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern / windfile).
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from functools import lru_cache
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
SER, SER_I = f"{FD}/Fraunces-SemiBold.ttf", f"{FD}/Fraunces-Italic.ttf"
MONO = {"r": f"{FD}/IBMPlexMono-Regular.ttf", "m": f"{FD}/IBMPlexMono-Medium.ttf", "b": f"{FD}/IBMPlexMono-SemiBold.ttf"}
NARROW = f"{FD}/ArchivoNarrow-Medium.ttf"
INK = (14, 15, 18); PAPER = (237, 231, 219); BLUE = (78, 132, 255); RED = (196, 64, 52); MUTE = (150, 146, 138); BLACK = (8, 8, 9)


@lru_cache(256)
def F(path, size): return ImageFont.truetype(MONO.get(path, path), int(size))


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
    """Soft dark drop under the drawing for legibility over footage (no glow: this look is paper, not light)."""
    al = im.split()[3]; out = layer()
    dk = Image.new("RGBA", im.size, (0, 0, 0, 0)); dk.putalpha(al.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a)))
    out.alpha_composite(dk, (0, 3)); out.alpha_composite(im); return out


def scrim(a, where="full"):
    im = layer()
    if a <= 0: return im
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = INK
    if where == "full": g[..., 3] = int(255 * a)
    else:
        y = np.arange(H, dtype=np.float32); ramp = np.clip((y - H * 0.45) / (H * 0.55), 0, 1) ** 1.3
        g[..., 3] = (255 * a * ramp)[:, None].astype(np.uint8)
    return Image.fromarray(g, "RGBA")


def typed(txt, k):
    """Typewriter: show the first n characters; returns (visible, cursor_on)."""
    n = int(len(txt) * min(1, max(0, k)) + 1e-6); return txt[:n], k < 1


def redact_reveal(im, box, k, col=BLACK):
    """Black redaction bar over box that slides off to the right as k -> 1 (the signature reveal)."""
    if k >= 1: return im
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(im); xs = x0 + (x1 - x0) * ease(k)
    d.rectangle([xs, y0, x1, y1], fill=col + (255,)); return im


def holes(d, x, y0, y1, a):
    """Two punched binder holes on the left edge of a card."""
    for yy in (y0 + (y1 - y0) * 0.28, y0 + (y1 - y0) * 0.72):
        d.ellipse([x - 9, yy - 9, x + 9, yy + 9], outline=PAPER + (int(150 * a),), width=2)


def card(d, x0, y0, x1, y1, a, tab=None):
    """Thin paper outline card with binder holes and an optional file tab label: the 'box' of this identity."""
    c = PAPER + (int(120 * a),)
    d.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], fill=c, width=2)
    holes(d, x0 + 34, y0, y1, a)
    if tab:
        f = F("b", 18); w = tw(tab, f, 4) + 40
        d.polygon([(x0 + 70, y0), (x0 + 86, y0 - 34), (x0 + 70 + w, y0 - 34), (x0 + 86 + w, y0)], fill=PAPER + (int(235 * a),))
        tdraw(d, x0 + 98, y0 - 10, tab, f, INK + (int(255 * a),), 4)


def pills(d, x, y, n, k, col=BLUE, r=9, per_row=25, gap=26):
    """Blue pill dots counting out (each dot = a fixed dose unit)."""
    m = int(n * k)
    for i in range(m):
        cx = x + (i % per_row) * gap; cy = y + (i // per_row) * gap
        d.rounded_rectangle([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], radius=int(r * 0.62), fill=col + (235,))


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=46):
    """Subtitles for German soundbites: Archivo Narrow, spoken word ivory, the rest dim, a blue strike under it."""
    f = F(NARROW, size); maxw = W - 520; lines, cur = [], []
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
            c = tuple(int(205 + (PAPER[i] - 205) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w1 + 0.05)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.35)))
            if u > 0: d.line([(x, y0 + li * lh + 9), (x + ww * u, y0 + li * lh + 9)], fill=BLUE + (int(230 * k),), width=3)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.3, W, H], fill=(0, 0, 0, int(95 * k)))
    band = band.filter(ImageFilter.GaussianBlur(30)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Lower third as a file entry: 'SUBJECT' line typed in mono, the name revealed from under a redaction bar."""
    L = min(dur, 5.0); k = ease(seg(t, 0.0, 0.45)) * (1 - inout(seg(t, L - 0.45, L)))
    if k <= 0: return layer()
    x, y = 150, 250; im = layer(); d = ImageDraw.Draw(im)
    lab, cur = typed("SUBJECT /", ease(seg(t, 0.0, 0.35)))
    tdraw(d, x, y - 78, lab, F("m", 20), BLUE + (255,), 4)
    fN = F(SER, 74); nw = fN.getlength(nm)
    d.text((x, y), nm, font=fN, fill=PAPER + (255,), anchor="ls")
    redact_reveal(im, (x - 6, y - 64, x + nw + 10, y + 14), seg(t, 0.25, 0.95))
    yy = y + 50
    if role:
        r, _ = typed(role.upper(), seg(t, 0.6, 1.3)); tdraw(d, x, yy, r, F("m", 22), PAPER + (235,), 2); yy += 32
    if where: tdraw(d, x, yy, "SOURCE / " + where.upper(), F("r", 16), MUTE + (int(230 * ease(seg(t, 1.0, 1.5))),), 3)
    out = layer(); out.alpha_composite(fade(shade(im, 14, 0.8), k)); return out


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl"):
    """Kicker typed as a file line, headline in Fraunces italic revealed from under a sliding redaction bar."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.66 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 140, H - 170
    kk, _ = typed(kicker.upper(), seg(t, 0.0, 0.6)); tdraw(d, x, y - 148, kk, F("m", 22), BLUE + (255,), 4)
    f = F(SER_I, 150)
    while f.getlength(headline) > W - 280: f = F(SER_I, f.size - 6)
    d.text((x - 4, y), headline, font=f, fill=PAPER + (255,), anchor="ls")
    hw = f.getlength(headline); redact_reveal(im, (x - 10, y - f.size * 0.82, x + hw + 14, y + f.size * 0.2), seg(t, 0.25, 1.0))
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def _roll(final, k):
    digs = [c for c in final if c.isdigit()]
    if not digs or k >= 1: return final
    val = int("".join(digs)); cur = str(int(val * k)).zfill(len(digs)); it = iter(cur)
    return "".join(next(it) if c.isdigit() else c for c in final)


def number(t, dur, value, label, sub=""):
    """A figure from the files: big Fraunces numerals count up, the label typed under it, a blue rule."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.66 * k)
    f = F(SER, 280)
    while f.getlength(value) > W - 360: f = F(SER, f.size - 10)
    im = layer(); d = ImageDraw.Draw(im)
    d.text((W / 2, H / 2 + 60), _roll(value, ease(seg(t, 0.05, 0.9))), font=f, fill=PAPER + (255,), anchor="ms")
    g = ease(seg(t, 0.3, 0.9)); d.line([(W / 2 - 260 * g, H / 2 + 100), (W / 2 + 260 * g, H / 2 + 100)], fill=BLUE + (230,), width=3)
    lb, _ = typed(label.upper(), seg(t, 0.4, 1.2)); tdraw(d, W / 2, H / 2 + 156, lb, F("m", 26), PAPER + (240,), 4, "c")
    if sub: tdraw(d, W / 2, H / 2 + 198, sub.upper(), F("r", 18), MUTE + (int(230 * ease(seg(t, 0.9, 1.4))),), 4, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate: a manila file tab 'AKTE 03' drops in, the title is typed then underlined in blue."""
    k = life(t, dur, 0.55, 0.5); out = scrim(0.84 * k); fo = 1 - inout(seg(t, dur - 0.5, dur))
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2
    g = ease(seg(t, 0.0, 0.55)); tab = f"AKTE {num}"; f = F("b", 30); w = tw(tab, f, 10) + 70
    ty = cy - 150 - 40 * (1 - g)
    d.polygon([(W / 2 - w / 2 - 18, ty + 52), (W / 2 - w / 2, ty), (W / 2 + w / 2, ty), (W / 2 + w / 2 + 18, ty + 52)], fill=PAPER + (int(240 * g),))
    tdraw(d, W / 2, ty + 38, tab, f, INK + (int(255 * g),), 10, "c")
    fT = F(SER_I, 190)
    while fT.getlength(ttl) > W - 300: fT = F(SER_I, fT.size - 8)
    vis, _ = typed(ttl, seg(t, 0.35, 0.35 + 0.05 * len(ttl)))
    d.text((W / 2 - fT.getlength(ttl) / 2, cy + 80), vis, font=fT, fill=PAPER + (255,), anchor="ls")
    u = ease(seg(t, 0.4 + 0.05 * len(ttl), 0.9 + 0.05 * len(ttl))); L = fT.getlength(ttl) / 2 * u
    d.line([(W / 2 - L, cy + 118), (W / 2 + L, cy + 118)], fill=BLUE + (230,), width=4)
    out.alpha_composite(fade(shade(im, 14), fo)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.52 * k); im = layer(); d = ImageDraw.Draw(im)
    vis, _ = typed(text, seg(t, 0.05, 0.05 + 0.045 * len(text)))
    f = F(SER_I, 132); d.text((W / 2 - f.getlength(text) / 2, H / 2 + 40), vis, font=f, fill=PAPER + (255,), anchor="ls")
    if sub: tdraw(d, W / 2, H / 2 + 110, sub.upper(), F("m", 24), BLUE + (int(240 * ease(seg(t, 0.5, 1.0))),), 6, "c")
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=120):
    """Statement in Fraunces italic, each line revealed from under its own redaction bar; last line blue."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.7 * k)
    f = F(SER_I, size)
    for ln in lines:
        while f.getlength(ln) > W - 260: f = F(SER_I, f.size - 6)
    im = layer(); d = ImageDraw.Draw(im); lh = f.size * 1.06; y = H / 2 - (len(lines) - 1) * lh / 2 + f.size * 0.3
    if kicker: tdraw(d, W / 2, y - f.size - 14, kicker.upper(), F("m", 22), BLUE + (235,), 5, "c")
    for i, ln in enumerate(lines):
        col = BLUE if (i == len(lines) - 1 and len(lines) > 1) else PAPER; lw = f.getlength(ln)
        d.text((W / 2, y + i * lh), ln, font=f, fill=col + (255,), anchor="ms")
        redact_reveal(im, (W / 2 - lw / 2 - 12, y + i * lh - f.size * 0.8, W / 2 + lw / 2 + 12, y + i * lh + f.size * 0.22), seg(t, 0.15 + 0.35 * i, 0.85 + 0.35 * i))
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who=""):
    """On-screen quote as a transcript excerpt: 'PROTOKOLL' line, words settle in, a blue margin rule."""
    out = scrim(0.7 * life(t, dur, 0.5, 0.45)); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = F(SER_I, 72); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > W - 660: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); im = layer(); d = ImageDraw.Draw(im); lh = 90
    y0 = H / 2 - (len(lines) - 1) * lh / 2 + 24; x0 = 340
    tdraw(d, x0, y0 - 96, "PROTOKOLL / TRANSCRIPT", F("m", 18), BLUE + (int(230 * fo * ease(seg(t, 0, 0.4))),), 5)
    d.line([(x0 - 50, y0 - 70), (x0 - 50, y0 - 70 + (len(lines) * lh + 30) * ease(seg(t, 0, 0.8)))], fill=BLUE + (int(220 * fo),), width=3)
    i = 0
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            a = ease(seg(t, 0.2 + i * per, 0.2 + i * per + 0.35)) * fo
            d.text((x, y0 + li * lh), wd, font=f, fill=PAPER + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.2 + n * per, 0.8 + n * per)) * fo
        tdraw(d, x0, y0 + len(lines) * lh + 20, "— " + who.upper(), F("m", 22), PAPER + (int(220 * a),), 3)
    out.alpha_composite(shade(im, 14)); return out


def board(t, dur, kicker, rows, note=""):
    """Dose ledger / file list: rows type in like a ledger page. rows = (label, value, note, highlight)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.8 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(88, int(620 / max(1, n))); top = H / 2 - n * rh / 2 + 40; x0, x1, x2 = 330, 860, W - 330
    im = layer(); d = ImageDraw.Draw(im)
    card(d, x0 - 90, top - 120, W - 250, top + n * rh + (70 if note else 30), k * fo, tab=kicker.upper()[:34])
    fl = F("m", int(rh * 0.32)); fv = F(SER, int(rh * 0.66)); fn = F("r", int(rh * 0.27))
    for i, (a, b, c, hi) in enumerate(rows):
        kr = ease(seg(t, 0.3 + i * 0.22, 0.6 + i * 0.22)) * fo
        if kr <= 0: continue
        y = top + i * rh + rh * 0.7; col = PAPER if hi else MUTE
        aa, _ = typed(a.upper(), seg(t, 0.3 + i * 0.22, 0.75 + i * 0.22)); tdraw(d, x0, y - 6, aa, fl, col + (int(255 * kr),), 2)
        d.text((x1, y + 6), b, font=fv, fill=(BLUE if hi else PAPER) + (int(255 * kr),), anchor="ls")
        tdraw(d, x2, y - 6, c.upper(), fn, col + (int(255 * kr),), 2, "r")
        d.line([(x0, top + (i + 1) * rh + 2), (x2, top + (i + 1) * rh + 2)], fill=PAPER + (int(34 * kr),), width=1)
    if note: tdraw(d, x0, top + n * rh + 46, note.upper(), F("r", 18), MUTE + (int(230 * ease(seg(t, 0.5 + n * 0.22, 1.0 + n * 0.22)) * fo),), 3)
    out.alpha_composite(shade(im, 10, 0.4)); return out


def dose(t, dur, mg, label, sub="", unit=50):
    """Dose made visible: the mg figure counts up while blue pill dots count out (1 dot = `unit` mg)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.78 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    im = layer(); d = ImageDraw.Draw(im); v = float(str(mg).replace(",", "")); g = ease(seg(t, 0.2, max(1.2, dur * 0.6)))
    n = int(round(v / unit)); per = 26 if n > 40 else 20; rows = math.ceil(n / per); gap = 30 if n > 40 else 40
    gx = W / 2 - (per - 1) * gap / 2; gy = H / 2 - 40 - rows * gap / 2
    pills(d, gx, gy, n, g, r=11 if n > 40 else 13, per_row=per, gap=gap)
    f = F(SER, 150); txt = f"{int(v * g):,}"
    d.text((W / 2, gy - 60), txt + " mg", font=f, fill=PAPER + (int(255 * fo),), anchor="ms")
    tdraw(d, W / 2, gy + rows * gap + 70, label.upper(), F("m", 26), PAPER + (int(240 * fo * ease(seg(t, 0.4, 1.0))),), 4, "c")
    tdraw(d, W / 2, gy + rows * gap + 110, (sub.upper() + "   ·   " if sub else "") + f"1 PILL = {unit} MG", F("r", 18), MUTE + (int(220 * fo * ease(seg(t, 0.8, 1.3))),), 4, "c")
    out.alpha_composite(shade(im, 12, 0.5)); return out


def stamp(t, dur, text, sub=""):
    """File header top-left: typed 'CLASSIFIED' line in faded official red + date line. No sticker."""
    k = life(t, dur, 0.35, 0.4); im = layer(); d = ImageDraw.Draw(im)
    tt, _ = typed(text.upper(), seg(t, 0, 0.6)); tdraw(d, 110, 112, tt, F("b", 30), RED + (int(255 * k),), 6)
    if sub: tdraw(d, 110, 150, sub.upper(), F("m", 20), PAPER + (int(235 * k * ease(seg(t, 0.5, 1.0))),), 4)
    d.line([(110, 166), (110 + 520 * ease(seg(t, 0.3, 0.9)), 166)], fill=PAPER + (int(120 * k),), width=1)
    return shade(im, 8, 0.6)


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = F("m", 16); txt = text.upper(); w = tw(txt, f, 2)
    tdraw(d, W - 64 - w - tw("SRC / ", f, 2), H - 50, "SRC / ", f, BLUE + (int(210 * a),), 2)
    tdraw(d, W - 64 - w, H - 50, txt, f, PAPER + (int(190 * a),), 2)
    return shade(im, 5, 0.6)


def medals(t, dur, rows, note=""):
    """Medal table as a ledger of years with a blue tally of golds (one tick per gold). rows = (year, golds, total, rank)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.8 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    im = layer(); d = ImageDraw.Draw(im); n = len(rows); rh = 110; top = H / 2 - n * rh / 2 + 30; x0 = 300
    card(d, x0 - 90, top - 110, W - 230, top + n * rh + 40, k * fo, tab="GOLD / OLYMPIC GAMES")
    for i, (yr, g, tot, rk) in enumerate(rows):
        t0 = 0.3 + i * (dur - 1.5) / max(1, n); kr = ease(seg(t, t0, t0 + 0.4)) * fo
        if kr <= 0: continue
        y = top + i * rh + rh * 0.62
        d.text((x0, y), str(yr), font=F(SER, 64), fill=PAPER + (int(255 * kr),), anchor="ls")
        m = int(g * ease(seg(t, t0 + 0.1, t0 + 0.9)))
        for j in range(m): xx = x0 + 230 + j * 18; d.line([(xx, y - 46), (xx, y - 6)], fill=BLUE + (int(255 * kr),), width=5)
        tdraw(d, W - 300, y - 30, f"{g} GOLD", F("b", 26), PAPER + (int(255 * kr),), 3, "r")
        tdraw(d, W - 300, y + 2, f"{tot} TOTAL · {rk}", F("r", 18), MUTE + (int(240 * kr),), 3, "r")
    if note: tdraw(d, x0, top + n * rh + 20, note.upper(), F("r", 18), MUTE + (int(230 * fo),), 3)
    out.alpha_composite(shade(im, 10, 0.4)); return out


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, dose=dose, medals=medals)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    ws = [(w, 0.28 * i, 0.28 * i + 0.24) for i, w in enumerate("I have to deal with the consequences of the doping abuse every single day.".split())]
    tests = [("subs", 6, ("subs", ws), 3.0), ("iname", 6, ("iname", "Andreas Krieger", "1986 European shot put champion, as Heidi", "Trans World Sport"), 2.2),
             ("title", 4, ("title", "Canberra · October 6, 1985", "47.60"), 2.2),
             ("number", 4, ("number", "10,000+", "athletes doped by the state", "1974 – 1989 · at least 12 sports"), 2.4),
             ("chapter", 4, ("chapter", "03", "The Plan"), 2.6), ("wipe", 4, ("wipe", ["They called them", "vitamins."], "Staatsplan 14.25"), 2.6),
             ("board", 6, ("board", "Marita Koch · Oral-Turinabol", [("1981", "530 mg", "per year", 0), ("1982", "—", "", 0), ("1984", "1,460 mg", "per year", 1)], "Source: Berendonk & Franke documents"), 4.5),
             ("dose", 6, ("dose", "2590", "Heidi Krieger · Oral-Turinabol, 1986", "Berendonk/Franke files"), 4.8),
             ("medals", 7, ("medals", [(1968, 9, 25, "5TH"), (1972, 20, 66, "3RD"), (1976, 40, 90, "2ND"), (1980, 47, 126, "2ND"), (1988, 37, 102, "2ND")], "A country of 17 million"), 6.5),
             ("stamp", 4, ("stamp", "Streng geheim · VVS", "State Plan 14.25 · Oct 23, 1974"), 2.0),
             ("quote", 5, ("quote", "The drugs didn't just affect my body. They also affected my soul.", "Andreas Krieger"), 4.5)]
    for nm, dur, spec, at in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
