"""Clarence Munyai tribute look: BLUE TRACK, NIGHT RAIN. One typeface (Anybody variable) whose letter WIDTH is the motion.
No serif, no italics, no mono labels, no rules, no pills, no side scrims. Off-white, deep blue, one warm light."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools")
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import modern as K
W, H = 1920, 1080
FT = "/home/user/YouTube-/tools/fonts/Anybody-VF.ttf"
WHITE, WARM, SOFT = (244, 240, 231), (255, 178, 108), (198, 208, 222)
def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 4
def io(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def life(t, dur, a=.4, b=.45): return min(io(t / a), io((dur - t) / b))
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
@lru_cache(4000)
def font(sz, wd=100, wg=800):
    f = ImageFont.truetype(FT, int(sz)); f.set_variation_by_axes([wd, wg]); return f
@lru_cache(3000)
def glyphs(txt, wd=100, wg=900, sz=300):
    f = font(sz, wd, wg); b = f.getbbox(txt); im = Image.new("L", (max(1, b[2] - b[0]), max(1, b[3] - b[1])), 0)
    ImageDraw.Draw(im).text((-b[0], -b[1]), txt, font=f, fill=255); return im
def tint(mask, col, a=1.):
    im = Image.new("RGBA", mask.size, tuple(col) + (0,)); im.putalpha(mask.point(lambda v: int(v * max(0, min(1, a))))); return im
def shade(lay, r=26, a=.55):
    s = lay.getchannel("A").resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(r / 4)).resize((W, H)).point(lambda v: int(v * a))
    out = Image.new("RGBA", (W, H), (3, 7, 14, 0)); out.putalpha(s); out.alpha_composite(lay); return out
_G = {}
def ground(kind, a):
    if kind not in _G:
        y = np.linspace(0, 1, H)[:, None] + 0 * np.zeros((1, W)); x = np.linspace(-1, 1, W)[None, :]
        m = {"low": np.clip((y - .46) / .5, 0, 1) ** 1.4, "all": .82 + .18 * np.clip(x ** 2 + (y * 2 - 1) ** 2, 0, 1)}[kind]
        _G[kind] = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    im = Image.new("RGBA", (W, H), (4, 9, 18, 0)); im.putalpha(_G[kind].point(lambda v: int(v * a))); return im
def put(lay, m, x, y, col=WHITE, a=1.): lay.alpha_composite(tint(m, col, a), (int(x), int(y))) if x >= 0 and y >= 0 else lay.paste(tint(m, col, a), (int(x), int(y)), tint(m, col, a))
def small(lay, x, y, txt, sz, a, col=SOFT, wd=104, wg=560, anchor="ls"): ImageDraw.Draw(lay).text((x, y), txt, font=font(sz, wd, wg), fill=tuple(col) + (int(255 * max(0, min(1, a))),), anchor=anchor)

def source(t, dur, text):
    im = blank()
    if text: small(im, W - 60, 924, text, 25, .8 * life(t, dur, .5, .6), WHITE, 100, 480, "rs")
    return shade(im, 10, .6) if text else im
K.source = source
def iname(t, dur, nm, role="", where=""):
    """The name opens up letter-width first, then the role slides out from under it."""
    im = ground("low", .62 * life(t, dur, .5, .5)); lay = blank(); a = life(t, dur, .35, .45)
    k = ease(t / 1.1); g = glyphs(nm, round(50 + 80 * k), 850, 104); y = 590 if role else 660
    put(lay, g, 92, y, WHITE, a)
    if role: small(lay, 94 - 26 * (1 - ease((t - .35) / .8)), y + g.height + 50, role, 36, a * io((t - .35) / .5), WARM, 108, 620)
    if where: small(lay, 94 - 26 * (1 - ease((t - .5) / .8)), y + g.height + 94, where, 27, a * .85 * io((t - .5) / .5), SOFT)
    im.alpha_composite(shade(lay)); return im
def subs(t, dur, words, size=46, y=880):
    """His words, lit as he says them."""
    im = blank()
    if not words: return im
    lines, cur = [], []
    for w in words:
        cur.append(w); n = sum(len(x[0]) + 1 for x in cur)
        if n >= 40 or (w[0].endswith((".", "?", "!", ",")) and n >= 18): lines.append(cur); cur = []
    if cur: lines.append(cur)
    act = None
    for i, ln in enumerate(lines):
        nx = lines[i + 1][0][1] if i + 1 < len(lines) else 1e9
        if ln[0][1] - .12 <= t < min(ln[-1][2] + .7, nx - .12): act = ln
    if act is None: return im
    im = ground("low", .62); lay = blank(); d = ImageDraw.Draw(lay); f = font(size, 106, 680); sp = d.textlength(" ", font=f) + 3
    x = (W - sum(d.textlength(w[0], font=f) for w in act) - sp * (len(act) - 1)) / 2
    for w in act:
        k = io((t - w[1] + .08) / .16); c = tuple(int(SOFT[i] * .82 * (1 - k) + WHITE[i] * k) for i in range(3))
        d.text((x, y), w[0], font=f, fill=c + (255,), anchor="ls"); x += d.textlength(w[0], font=f) + sp
    im.alpha_composite(shade(lay, 14, .8)); return im
def wall(t, dur, lines, hot=-1, dim=.78):
    """Full-screen justified type: every line fills the same width, each one stretching open."""
    im = ground("all", dim * life(t, dur, .35, .4)); lay = blank(); wid = 1560; n = len(lines); a = life(t, dur, .2, .4)
    hs = []; wds = []
    for ln in lines:
        wd = 150 if len(ln) <= 6 else 118 if len(ln) <= 11 else 92
        g = glyphs(ln, wd); hs.append(g.height * wid / g.width); wds.append(wd)
    gap = 26; s = min(1, (690 - gap * (n - 1)) / sum(hs)); W2 = wid * (s if s < .72 else 1); y = 540 - (sum(hs) * s + gap * (n - 1)) / 2
    z = 1 + .035 * t / dur
    for i, ln in enumerate(lines):
        k = ease((t - .13 * i) / .95)
        if k > 0:
            g = glyphs(ln, round(50 + (wds[i] - 50) * k)); h = hs[i] * s; full = glyphs(ln, wds[i]); w = W2 * (g.width * (h / g.height)) / (full.width * (h / full.height)) if s >= .72 else wid * s * g.width / g.height * full.height / full.width
            m = g.resize((max(1, int(w * z)), max(1, int(h * z))), Image.LANCZOS); x = (W - W2) / 2 if i % 2 == 0 else (W + W2) / 2 - w
            put(lay, m, 960 + (x - 960) * z, 540 + (y - 540) * z, WARM if i == hot else WHITE, a * io((t - .13 * i) / .25))
        y += hs[i] * s + gap
    im.alpha_composite(shade(lay)); return im
def big(t, dur, val, label="", sub=""):
    """One number, enormous, standing on the bottom of the frame."""
    im = ground("low", .85 * life(t, dur, .4, .45)); lay = blank(); a = life(t, dur, .22, .45); k = ease(t / 1.2)
    full = glyphs(val, 150); h = min(330, 1500 * full.height / full.width); g = glyphs(val, round(50 + 100 * k)); m = g.resize((int(g.width * h / g.height), int(h)), Image.LANCZOS)
    y = 800 - h; put(lay, m, 90 + 10 * t / dur, y, WHITE, a)
    if label: small(lay, 96, 858, label, 44, a * io((t - .35) / .5), WARM, 108, 680)
    if sub: small(lay, 96, 904, sub, 28, a * .9 * io((t - .5) / .5), SOFT)
    im.alpha_composite(shade(lay)); return im
def knock(t, dur, txt, hold=1.0):
    """Black frame, the footage only shows through the number; then the camera flies through the decimal point."""
    k = max(0, (t - hold) / (dur - hold)); s = 1 + .04 * min(t, hold) / hold + 42 * k ** 3.2
    g = _KN.setdefault(txt, None) or _KN.__setitem__(txt, glyphs(txt, 140, 900, 1500)) or _KN[txt]
    base = 1560 / g.width; dot = _dot(txt); cx, cy = dot
    sc = 1 / (base * s); fx, fy = 960 + (cx * base - 780) * max(0, 1 - 2.2 * k) , 540 + (cy * base - g.height * base / 2) * max(0, 1 - 2.2 * k)
    m = g.transform((W, H), Image.AFFINE, (sc, 0, cx - fx * sc, 0, sc, cy - fy * sc), Image.BICUBIC)
    a = m.point(lambda v: 255 - v); im = Image.new("RGBA", (W, H), (3, 6, 12, 0)); im.putalpha(a.point(lambda v: int(v * (1 - io((k - .82) / .18))))); return im
_KN = {}
def _dot(txt):
    g = glyphs(txt, 140, 900, 1500); i = txt.find("."); f = font(1500, 140, 900); b = f.getbbox(txt); x0 = f.getlength(txt[:i]) - b[0]; x1 = f.getlength(txt[:i + 1]) - b[0]
    a = np.asarray(g)[int(g.height * .9), int(x0):int(x1)]; ix = np.where(a > 128)[0]; return (int(x0) + (ix[0] + ix[-1]) / 2, g.height * .9)
def runner(t, dur, nm, tm, sub="", side="r"):
    """Name and time beside an animated runner."""
    im = blank(); lay = blank(); a = life(t, dur, .3, .4); k = ease(t / 1.0); X = 1830 if side == "r" else 90
    g = glyphs(tm, round(50 + 60 * k), 900); h = 150; m = g.resize((int(g.width * h / g.height), h), Image.LANCZOS); put(lay, m, X - m.width if side == "r" else X, 520, WHITE, a)
    n = glyphs(nm, 108, 800, 56); put(lay, n, X - n.width if side == "r" else X, 425, WARM, a * io((t - .2) / .4))
    if sub: small(lay, X, 746, sub, 32, a * io((t - .4) / .5), WHITE, 104, 560, "rs" if side == "r" else "ls")
    im.alpha_composite(shade(lay, 40, .85)); return im
def pair(t, dur, items):
    """Wide shot labels under each runner: (x, name, time)."""
    im = ground("low", .7 * life(t, dur, .4, .4)); lay = blank(); a = life(t, dur, .3, .4)
    for i, (x, nm, tm, hot) in enumerate(items):
        k = ease((t - .25 * i) / 1.0); g = glyphs(tm, round(50 + 60 * k), 900); h = 104; m = g.resize((int(g.width * h / g.height), h), Image.LANCZOS); put(lay, m, x - m.width / 2, 940, WARM if hot else WHITE, a * io((t - .25 * i) / .3))
        small(lay, x, 922, nm, 36, a * io((t - .25 * i - .15) / .4), WHITE, 108, 700, "ms")
    im.alpha_composite(shade(lay, 20, .8)); return im
def note(t, dur, text):
    im = blank(); small(im, 60, 184, text, 24, .85 * life(t, dur, .3, .3), WHITE, 104, 560); return shade(im, 10, .7)
def life_dates(t, dur, nm, yrs):
    im = blank(); lay = blank(); a = life(t, dur, 1.0, .1); g = glyphs(nm, round(60 + 50 * ease(t / 2.2)), 850, 110); put(lay, g, 960 - g.width / 2, 330, WHITE, a)
    small(lay, 960, 330 + g.height + 74, yrs, 46, a * io((t - .8) / .9), WARM, 108, 620, "ms"); im.alpha_composite(shade(lay, 30, .7)); return im
K.KINDS.update(source=source, iname=iname, name=iname, subs=subs, wall=wall, big=big, knock=knock, runner=runner, pair=pair, note=note, life=life_dates)
if __name__ == "__main__":
    o = sys.argv[1]; bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H)); T = [("wall1", 2, ("wall", ["SIX TIMES", "HE QUALIFIED", "STILL LEFT HOME"], 2)), ("wall2", 2, ("wall", ["37.65", "AFRICAN RECORD"], 0)), ("big", 2, ("big", "31.61", "World U20 best, 300 metres", "Pretoria, 2017")),
      ("iname", 2, ("iname", "Clarence Munyai", "South African 200m record holder", "The Sias du Plessis Show, March 2026")), ("knock0", .8, ("knock", "19.69")), ("knock1", 1.9, ("knock", "19.69")), ("knock2", 2.4, ("knock", "19.69")), ("runner", 2, ("runner", "Wayde van Niekerk", "19.84", "The old national record, 2017")),
      ("subs", 1.0, ("subs", [("I", 0, .2), ("never", .2, .5), ("thought", .5, .8), ("I", .8, .9), ("was", .9, 1.1), ("going", 1.1, 1.3), ("to", 1.3, 1.4), ("run", 1.4, 1.6), ("that", 1.6, 1.8), ("quick.", 1.8, 2.2)])), ("pair", 2, ("pair", [(700, "Clarence Munyai", "19.69", 1), (1450, "Frankie Fredericks", "19.68", 0)]))]
    for n, t, s in T: f = bg.copy(); f.alpha_composite(K.KINDS[s[0]](t, 2.8 if s[0] == "knock" else 4, *s[1:])); f.convert("RGB").save(f"{o}/{n}.jpg", quality=88)
