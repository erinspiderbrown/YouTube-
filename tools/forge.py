"""IRON SHARPENS IRON: visual identity for the Sha'Carri Richardson video (2 Dec 2026).

Built from the story: her own line about her training group, "iron sharpens iron", and the 2021 flame-orange hair.
  - type: Syne ExtraBold (wide, sharp display face) for headlines + IBM Plex Mono for data labels/datelines +
    Space Grotesk for subtitles and names. No Inter/Anton/Bebas, no pills, no glass boxes.
  - palette: forged steel (cool light grey), gunmetal graphite, and one accent: molten ember orange (her 2021 hair),
    used only for heat, never as a filled box.
  - motifs: text is "forged" in: a molten edge sweeps left to right, letters come out glowing ember and cool to steel
    behind it, with a few sparks off the edge; brushed-steel plates with a bevel for names and tables; two parallel
    thin bars (two lanes, two athletes) as rules. Smooth eases, no slams.
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern).
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from functools import lru_cache
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
SY, SG, MO, MOS = f"{FD}/Syne[wght].ttf", f"{FD}/SpaceGrotesk[wght].ttf", f"{FD}/IBMPlexMono-Medium.ttf", f"{FD}/IBMPlexMono-SemiBold.ttf"
STEEL = (222, 226, 230); GRAPH = (15, 16, 18); EMBER = (255, 104, 26); HOT = (255, 200, 120); MUTE = (128, 136, 144)


@lru_cache(256)
def F(path, size, wt=None):
    f = ImageFont.truetype(path, int(size))
    if wt:
        try: f.set_variation_by_axes([wt])
        except Exception: pass
    return f


def SYN(size): return F(SY, size, 800)
def GRO(size, wt=500): return F(SG, size, wt)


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
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = GRAPH
    if where == "full": g[..., 3] = int(255 * a)
    else:
        y = np.arange(H, dtype=np.float32); ramp = np.clip((y - H * 0.40) / (H * 0.60), 0, 1) ** 1.3
        g[..., 3] = (255 * a * ramp)[:, None].astype(np.uint8)
    return Image.fromarray(g, "RGBA")


@lru_cache(8)
def _brushed(w, h, seed=2):
    """Brushed gunmetal: horizontal streak noise, a soft top highlight, darker bottom."""
    rng = np.random.default_rng(seed)
    streak = rng.normal(0, 1, (h, 1)).astype(np.float32) * 0.5 + rng.normal(0, 1, (h, w)).astype(np.float32) * 0.18
    streak = np.cumsum(streak, 1) / np.sqrt(np.arange(1, w + 1))[None, :] * 0.03
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    v = 34 + 10 * (1 - y) + streak * 30 + rng.normal(0, 1.2, (h, w))
    rgb = np.stack([v * 0.95, v * 0.98, v * 1.04], -1)
    a = np.concatenate([rgb, np.full((h, w, 1), 238)], -1).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(a, "RGBA"); d = ImageDraw.Draw(im)
    d.line([(0, 0), (w, 0)], fill=(190, 196, 204, 200), width=2); d.line([(0, h - 1), (w, h - 1)], fill=(0, 0, 0, 220), width=2)
    return im


def plate(w, h, seed=2): return _brushed(int(w), int(h), seed).copy()


def bars(d, x0, x1, y, a, col=STEEL, gap=7):
    """Two parallel thin bars (two lanes): the rule motif."""
    if x1 <= x0: return
    d.line([(x0, y), (x1, y)], fill=col + (int(255 * a),), width=2); d.line([(x0, y + gap), (x1, y + gap)], fill=EMBER + (int(230 * a),), width=2)


def forge(im, box, k, sparks=True, seed=0):
    """Molten reveal of everything drawn in `im` inside box (x0,y0,x1,y1): a glowing edge sweeps left to right; text
    behind it starts ember and cools to steel over ~180 px; sparks fly off the edge. k: 0..1 (1 = settled steel)."""
    x0, y0, x1, y1 = [int(v) for v in box]; x0 = max(0, x0); y0 = max(0, y0); x1 = min(W, x1); y1 = min(H, y1)
    if x1 <= x0 or y1 <= y0: return im
    a = np.asarray(im).astype(np.float32); sub = a[y0:y1, x0:x1]
    span = (x1 - x0) * 1.25; xs = x0 + span * ease(k) - 40
    cols = np.arange(x0, x1, dtype=np.float32)[None, :]
    vis = np.clip((xs - cols) / 10.0, 0, 1)
    heat = np.exp(-np.clip(xs - cols, 0, None) / 170.0) * (k < 1)
    hc = np.array(HOT, np.float32); ec = np.array(EMBER, np.float32)
    tgt = sub[..., :3].copy()
    hot = (hc * np.clip(heat * 2 - 1, 0, 1)[..., None] + ec * (1 - np.clip(heat * 2 - 1, 0, 1))[..., None])
    sub[..., :3] = tgt * (1 - heat[..., None]) + hot * heat[..., None]
    sub[..., 3] *= vis
    a[y0:y1, x0:x1] = sub
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    if 0 < k < 1:
        g = np.zeros_like(a); g[y0:y1, x0:x1, :3] = EMBER; g[y0:y1, x0:x1, 3] = sub[..., 3] * heat * 0.9
        glow = Image.fromarray(g.clip(0, 255).astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(14))
        base = layer(); base.alpha_composite(glow); base.alpha_composite(out); out = base
        d = ImageDraw.Draw(out); ex = min(xs, x1)
        if x0 < ex < x1:
            d.line([(ex, y0 + 4), (ex, y1 - 4)], fill=HOT + (170,), width=2)
            if sparks:
                rng = np.random.default_rng(int(k * 400) + seed)
                for _ in range(9):
                    sy = rng.uniform(y0, y1); l = rng.uniform(6, 26); ang = rng.uniform(-0.9, 0.5)
                    sx = ex + rng.uniform(0, 30)
                    d.line([(sx, sy), (sx + l * np.cos(ang), sy + l * np.sin(ang))], fill=HOT + (int(rng.uniform(120, 230)),), width=2)
    return out


def _roll(final, k):
    digs = [c for c in final if c.isdigit()]
    if not digs or k >= 1: return final
    val = int("".join(digs)); cur = str(int(val * k)).zfill(len(digs)); it = iter(cur)
    return "".join(next(it) if c.isdigit() else c for c in final)


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=46):
    """Interview subtitles: Space Grotesk, spoken word steel-white, the rest dim, a thin ember tick under it."""
    f = GRO(size, 500); maxw = W - 520; lines, cur = [], []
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
            c = tuple(int(170 + (STEEL[i] - 170) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w1 + 0.05)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.35)))
            if u > 0: d.line([(x, y0 + li * lh + 10), (x + ww * u, y0 + li * lh + 10)], fill=EMBER + (int(230 * k),), width=3)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.3, W, H], fill=(0, 0, 0, int(105 * k)))
    band = band.filter(ImageFilter.GaussianBlur(30)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Name label on a brushed-steel plate, top-left; the name is forged in, role in ember mono caps."""
    L = min(dur, 5.0); k = ease(seg(t, 0.0, 0.5)) * (1 - inout(seg(t, L - 0.45, L)))
    if k <= 0: return layer()
    fN = SYN(54); fR = F(MOS, 20); fS = F(MO, 17)
    wN = max(fN.getlength(nm), tw(role.upper(), fR, 3) if role else 0, tw(where.upper(), fS, 2) if where else 0) + 96
    hN = 132 + (26 if where else 0); pl = plate(wN, hN, seed=len(nm))
    im = layer(); x0 = int(110 - (1 - ease(seg(t, 0, 0.5))) * 50); y0 = 140
    im.alpha_composite(pl, (x0, y0)); d = ImageDraw.Draw(im)
    d.rectangle([x0, y0, x0 + 6, y0 + hN], fill=EMBER + (255,))
    tx = layer(); dt = ImageDraw.Draw(tx); dt.text((x0 + 36, y0 + 74), nm, font=fN, fill=STEEL + (255,), anchor="ls")
    im.alpha_composite(forge(tx, (x0 + 30, y0 + 16, x0 + wN, y0 + 92), seg(t, 0.15, 1.1), seed=len(nm)))
    if role: tdraw(d, x0 + 36, y0 + 110, role.upper(), fR, EMBER + (int(255 * ease(seg(t, 0.5, 0.9))),), 3)
    if where: tdraw(d, x0 + 36, y0 + 138, where.upper(), fS, MUTE + (255,), 2)
    return fade(shade(im, 18, 0.6), k)


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl"):
    """Lower headline: mono kicker over the two bars, big Syne headline forged in."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.68 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 140, H - 168
    f = SYN(138)
    while f.getlength(headline) > W - 280: f = SYN(f.size - 6)
    hw = f.getlength(headline)
    bars(d, x, x + max(hw, 560) * ease(seg(t, 0.0, 0.6)), y - f.size - 30, 1)
    tdraw(d, x, y - f.size - 46, kicker.upper(), F(MOS, 24), STEEL + (int(235 * ease(seg(t, 0.1, 0.5))),), 3)
    tx = layer(); ImageDraw.Draw(tx).text((x - 4, y), headline, font=f, fill=STEEL + (255,), anchor="ls")
    im.alpha_composite(forge(tx, (x - 10, y - f.size * 0.9, x + hw + 14, y + f.size * 0.25), seg(t, 0.2, 1.15), seed=len(headline)))
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def number(t, dur, value, label, sub=""):
    """A figure forged in big: Syne numerals roll then cool, mono label under the two bars."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.66 * k)
    f = SYN(260)
    while f.getlength(value) > W - 360: f = SYN(f.size - 10)
    im = layer(); d = ImageDraw.Draw(im); vw = f.getlength(value)
    tx = layer(); ImageDraw.Draw(tx).text((W / 2, H / 2 + 60), _roll(value, ease(seg(t, 0.05, 0.85))), font=f, fill=STEEL + (255,), anchor="ms")
    im.alpha_composite(forge(tx, (W / 2 - vw / 2 - 20, H / 2 + 60 - f.size * 0.8, W / 2 + vw / 2 + 20, H / 2 + 90), seg(t, 0.0, 1.0), seed=7))
    g = ease(seg(t, 0.3, 0.9)); bars(d, W / 2 - 260 * g, W / 2 + 260 * g, H / 2 + 104, g)
    tdraw(d, W / 2, H / 2 + 166, label.upper(), F(MOS, 30), STEEL + (int(250 * ease(seg(t, 0.4, 0.9))),), 4, "c")
    if sub: tdraw(d, W / 2, H / 2 + 208, sub.upper(), F(MO, 20), MUTE + (int(230 * ease(seg(t, 0.9, 1.4))),), 3, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate: 'IRON SHARPENS IRON · 03' in mono, title forged in, the two bars above and below."""
    k = life(t, dur, 0.55, 0.5); out = scrim(0.86 * k); fo = 1 - inout(seg(t, dur - 0.5, dur))
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2
    fT = SYN(170)
    while fT.getlength(ttl) > W - 300: fT = SYN(fT.size - 8)
    tw_ = fT.getlength(ttl); half = max(tw_ / 2 + 60, 500) * ease(seg(t, 0.0, 0.7))
    bars(d, W / 2 - half, W / 2 + half, cy - 140, 1); bars(d, W / 2 - half, W / 2 + half, cy + 92, 1)
    tdraw(d, W / 2, cy - 166, f"IRON SHARPENS IRON  ·  {num}", F(MOS, 24), EMBER + (int(255 * ease(seg(t, 0.2, 0.6))),), 6, "c")
    tx = layer(); ImageDraw.Draw(tx).text((W / 2, cy + 56), ttl, font=fT, fill=STEEL + (255,), anchor="ms")
    im.alpha_composite(forge(tx, (W / 2 - tw_ / 2 - 10, cy - 110, W / 2 + tw_ / 2 + 12, cy + 84), seg(t, 0.3, 1.3), seed=int(num) if num.isdigit() else 3))
    out.alpha_composite(fade(shade(im, 14), fo)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.55 * k); im = layer(); d = ImageDraw.Draw(im)
    f = SYN(120); w = f.getlength(text)
    tx = layer(); ImageDraw.Draw(tx).text((W / 2 - w / 2, H / 2 + 40), text, font=f, fill=STEEL + (255,), anchor="ls")
    im.alpha_composite(forge(tx, (W / 2 - w / 2 - 10, H / 2 - 90, W / 2 + w / 2 + 12, H / 2 + 70), seg(t, 0.05, 1.0)))
    if sub: tdraw(d, W / 2, H / 2 + 112, sub.upper(), F(MOS, 24), EMBER + (int(240 * ease(seg(t, 0.5, 1.0))),), 4, "c")
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=112):
    """Statement: Syne lines forged in one by one; the last line stays ember-hot."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.72 * k)
    f = SYN(size)
    for ln in lines:
        while f.getlength(ln) > W - 260: f = SYN(f.size - 6)
    im = layer(); d = ImageDraw.Draw(im); lh = f.size * 1.12; y = H / 2 - (len(lines) - 1) * lh / 2 + f.size * 0.3
    if kicker: tdraw(d, W / 2, y - f.size - 20, kicker.upper(), F(MOS, 24), STEEL + (230,), 4, "c")
    for i, ln in enumerate(lines):
        col = EMBER if (i == len(lines) - 1 and len(lines) > 1) else STEEL; lw = f.getlength(ln)
        ly = layer(); ImageDraw.Draw(ly).text((W / 2, y + i * lh), ln, font=f, fill=col + (255,), anchor="ms")
        im.alpha_composite(forge(ly, (W / 2 - lw / 2 - 12, y + i * lh - f.size * 0.9, W / 2 + lw / 2 + 12, y + i * lh + f.size * 0.25), seg(t, 0.15 + 0.35 * i, 1.0 + 0.35 * i), seed=i))
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who=""):
    """Quote: a tall ember bar on the left, Space Grotesk words settle in, attribution in mono under the two bars."""
    out = scrim(0.72 * life(t, dur, 0.5, 0.45)); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = GRO(66, 500); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > W - 640: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); im = layer(); d = ImageDraw.Draw(im); lh = 88
    y0 = H / 2 - (len(lines) - 1) * lh / 2 + 24; x0 = 330
    g = ease(seg(t, 0, 0.6)); top = y0 - 70; bot = y0 + (len(lines) - 1) * lh + 20
    d.rectangle([x0 - 70, top + (bot - top) * (1 - g), x0 - 62, bot], fill=EMBER + (int(255 * fo),))
    i = 0
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            a = ease(seg(t, 0.2 + i * per, 0.2 + i * per + 0.35)) * fo
            d.text((x, y0 + li * lh), wd, font=f, fill=STEEL + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.2 + n * per, 0.8 + n * per)) * fo; yy = y0 + len(lines) * lh + 4
        bars(d, x0, x0 + 90 * a, yy, a)
        tdraw(d, x0, yy + 48, who.upper(), F(MOS, 22), STEEL + (int(230 * a),), 3)
    out.alpha_composite(shade(im, 14)); return out


def board(t, dur, kicker, rows, note=""):
    """Results sheet on a brushed-steel plate: mono header, rows forged in; the highlight row ember.
    rows = (label, value, note, highlight)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.6 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(90, int(600 / max(1, n))); pw = 1180; ph = n * rh + 200 + (40 if note else 0)
    pl = plate(pw, ph, seed=n + 3); d = ImageDraw.Draw(pl); x0, x1, x2 = 60, 650, pw - 60
    tdraw(d, x0, 82, kicker.upper(), F(MOS, 28), STEEL + (255,), 3); bars(d, x0, x2, 106, 1)
    fl = F(MOS, int(rh * 0.30)); fv = SYN(int(rh * 0.56)); fn = F(MO, int(rh * 0.25))
    for i, (a, b, c, hi) in enumerate(rows):
        kr = ease(seg(t, 0.35 + i * 0.25, 0.7 + i * 0.25))
        if kr <= 0: continue
        y = 140 + i * rh + rh * 0.68; col = EMBER if hi else STEEL
        tdraw(d, x0, y - 4, a.upper(), fl, col + (int(255 * kr),), 2)
        d.text((x1, y + 6), b, font=fv, fill=col + (int(255 * kr),), anchor="ls")
        tdraw(d, x2, y - 4, c.upper(), fn, MUTE + (int(255 * kr),), 1, "r")
        d.line([(x0, 140 + (i + 1) * rh), (x2, 140 + (i + 1) * rh)], fill=STEEL + (int(40 * kr),), width=1)
    if note: tdraw(d, x0, ph - 36, note.upper(), F(MO, 18), MUTE + (int(255 * ease(seg(t, 0.6 + n * 0.25, 1.1 + n * 0.25))),), 1)
    im = layer(); yy = H / 2 - ph / 2 + (1 - ease(seg(t, 0, 0.55))) * 40; im.alpha_composite(pl, (int(W / 2 - pw / 2), int(yy)))
    ImageDraw.Draw(im).rectangle([int(W / 2 - pw / 2), int(yy), int(W / 2 - pw / 2) + 6, int(yy) + ph], fill=EMBER + (255,))
    out.alpha_composite(fade(shade(im, 26, 0.6), k * fo)); return out


def headline(t, dur, outlet, text, date_=""):
    """A real headline set on a steel plate: outlet in mono, headline in Syne, forged in."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.55 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = SYN(70); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > 1060: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    pw = 1220; ph = 200 + len(lines) * 86; pl = plate(pw, ph, seed=len(text)); d = ImageDraw.Draw(pl)
    tdraw(d, 70, 72, outlet.upper(), F(MOS, 24), EMBER + (255,), 5); bars(d, 70, pw - 90, 92, 1)
    if date_: tdraw(d, pw - 90, 72, date_.upper(), F(MO, 20), MUTE + (255,), 1, "r")
    tx = Image.new("RGBA", pl.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
    for i, ln in enumerate(lines): dt.text((70, 186 + i * 86), " ".join(ln), font=f, fill=STEEL + (255,), anchor="ls")
    im = layer(); g = ease(seg(t, 0.0, 0.6)); px, py = int(W / 2 - pw / 2), int(H / 2 - ph / 2 + (1 - g) * 50)
    im.alpha_composite(pl, (px, py)); big = layer(); big.alpha_composite(tx, (px, py))
    im.alpha_composite(forge(big, (px + 60, py + 120, px + pw - 40, py + ph - 20), seg(t, 0.3, 1.3)))
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def stamp(t, dur, text, sub=""):
    """'ON THE RECORD' line top-left: ember mono caps over the two bars, detail line in steel."""
    k = life(t, dur, 0.35, 0.4); im = layer(); d = ImageDraw.Draw(im)
    tdraw(d, 110, 112, text.upper(), F(MOS, 28), EMBER + (int(255 * k),), 4)
    if sub: tdraw(d, 110, 152, sub.upper(), GRO(22, 500), STEEL + (int(235 * k * ease(seg(t, 0.4, 0.9))),), 2)
    bars(d, 110, 110 + 520 * ease(seg(t, 0.2, 0.8)), 172, k * 0.8)
    return shade(im, 8, 0.6)


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = F(MO, 17); txt = text.upper(); w = tw(txt, f, 1)
    tdraw(d, W - 64 - w, H - 48, txt, f, STEEL + (int(190 * a),), 1)
    d.line([(W - 64 - w, H - 70), (W - 64 - w + 40, H - 70)], fill=EMBER + (int(220 * a),), width=2)
    return shade(im, 5, 0.6)


def h2h(t, dur, kicker, a_name, b_name, rows, note=""):
    """Head-to-head: two columns (her vs her), each row a meet; the winner's time forged ember.
    rows = (meet, a_time, b_time, winner 'a'|'b')."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.66 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = 86; pw = 1240; ph = n * rh + 230 + (36 if note else 0)
    pl = plate(pw, ph, seed=11); d = ImageDraw.Draw(pl); xm, xa, xb = 60, 700, 1000
    tdraw(d, xm, 82, kicker.upper(), F(MOS, 26), STEEL + (255,), 3); bars(d, xm, pw - 60, 104, 1)
    tdraw(d, xa, 160, a_name.upper(), F(MOS, 22), STEEL + (255,), 2, "c"); tdraw(d, xb, 160, b_name.upper(), F(MOS, 22), STEEL + (255,), 2, "c")
    fv = SYN(46); fl = GRO(30, 500)
    for i, (m, a_, b_, win) in enumerate(rows):
        kr = ease(seg(t, 0.4 + i * 0.3, 0.75 + i * 0.3))
        if kr <= 0: continue
        y = 190 + i * rh + rh * 0.62
        d.text((xm, y), m, font=fl, fill=STEEL + (int(255 * kr),), anchor="ls")
        d.text((xa, y + 4), a_, font=fv, fill=(EMBER if win == "a" else MUTE) + (int(255 * kr),), anchor="ms")
        d.text((xb, y + 4), b_, font=fv, fill=(EMBER if win == "b" else MUTE) + (int(255 * kr),), anchor="ms")
        d.line([(xm, 190 + (i + 1) * rh), (pw - 60, 190 + (i + 1) * rh)], fill=STEEL + (int(40 * kr),), width=1)
    if note: tdraw(d, xm, ph - 34, note.upper(), F(MO, 18), MUTE + (255,), 1)
    im = layer(); yy = H / 2 - ph / 2 + (1 - ease(seg(t, 0, 0.55))) * 40; im.alpha_composite(pl, (int(W / 2 - pw / 2), int(yy)))
    ImageDraw.Draw(im).rectangle([int(W / 2 - pw / 2), int(yy), int(W / 2 - pw / 2) + 6, int(yy) + ph], fill=EMBER + (255,))
    out.alpha_composite(fade(shade(im, 26, 0.6), k * fo)); return out


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, headline=headline, h2h=h2h)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    ws = [(w, 0.28 * i, 0.28 * i + 0.24) for i, w in enumerate("I'm not back, I'm better. It just was me that stamped in my way.".split())]
    tests = [("subs", 6, ("subs", ws), 2.4), ("iname", 6, ("iname", "Sha'Carri Richardson", "2023 world 100m champion", "Press conference, 2023"), 0.75),
             ("title", 4, ("title", "NCAA Championships · Austin · June 2019", "10.75"), 0.8),
             ("number", 4, ("number", "10.65", "world champion", "Budapest · August 21, 2023"), 2.4),
             ("chapter", 4, ("chapter", "03", "The New Queen"), 0.95), ("wipe", 4, ("wipe", ["Same camp.", "New queen."], "2025"), 2.6),
             ("h2h", 6, ("h2h", "2026 · 100m head to head", "Sha'Carri", "Melissa", [("Prefontaine Classic", "10.79", "10.78", "b"), ("Silesia", "10.96", "10.78", "b"), ("Ultimate Championship", "10.76", "10.62", "b")], "Melissa 3, Sha'Carri 0"), 4.5),
             ("quote", 5, ("quote", "Iron sharpens iron.", "Sha'Carri Richardson, 2026"), 3.5),
             ("stamp", 4, ("stamp", "On the record", "Not confirmed by Richardson or Star Athletics"), 2.0)]
    for nm, dur, spec, at in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
