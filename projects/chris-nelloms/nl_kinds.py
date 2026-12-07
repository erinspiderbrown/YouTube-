"""Chris Nelloms "Two Clocks" overlay kinds for tools/modern.py render(): frame(t, dur, *args) -> RGBA 1920x1080.
Amber clock = his races. Red clock = the case (inmate number, the sentence, 2039). Syne / Fraunces italic / IBM Plex Mono.
Smooth eases only (no slams). Import after modern: registers into modern.KINDS and replaces modern.source."""
import math, random, sys
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageDraw, ImageFilter
import modern as K
from nlgfx import (W, H, INK, AMBER, AMBER_OFF, RED, RED_OFF, CREAM, DIM, syne, quote_font, mono, tracked, clock)

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.45, b=0.45):
    return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def fade(im, k):
    if k >= 0.999: return im
    a = im.getchannel("A").point(lambda v: int(v * max(0, k))); im.putalpha(a); return im
def colr(c): return (AMBER, AMBER_OFF) if c in ("amber", None, "") else (RED, RED_OFF)

def _scrim(a):
    im = Image.new("RGBA", (W, H), INK + (int(a),)); return im
def _vig(im, k=0.5):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((-W * 0.2, -H * 0.25, W * 1.2, H * 1.25), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(W * 0.08)); d = Image.new("RGBA", (W, H), (0, 0, 0, 255)); d.putalpha(m.point(lambda v: int((255 - v) * k)))
    im.alpha_composite(d); return im

def _roll(text, t, settle=0.7, seed=1):
    """Digits cycle and settle left to right, like a race clock catching the finish."""
    rnd = random.Random(int(t * 24) * 31 + seed); out = []
    n = len([c for c in text if c.isdigit()]); i = 0
    for c in text:
        if c.isdigit():
            done = t >= settle * (0.45 + 0.55 * i / max(1, n - 1)); i += 1
            out.append(c if done else str(rnd.randint(0, 9)))
        else: out.append(c)
    return "".join(out)

# ---------------------------------------------------------------- chapter: the clock card
def chapter(t, dur, time_text, label, sub="", color="amber"):
    on, off = colr(color); k = inout(t, dur, 0.5, 0.55)
    im = _vig(_scrim(225 * k), 0.6 * k)
    c = clock(_roll(time_text, t - 0.15, 0.9), 230, on, off)
    y = 300 + 14 * (1 - ease(t / 0.8)); im.alpha_composite(fade(c, k), ((W - c.width) // 2, int(y)))
    d = ImageDraw.Draw(im)
    ka = int(255 * k * ease((t - 0.55) / 0.5))
    tracked(d, (W // 2, 630), label.upper(), mono(26, "SemiBold"), on + (ka,), track=0.3, anchor="c")
    if sub:
        f = syne(62, 700); tw = d.textlength(sub, font=f)
        d.text(((W - tw) / 2, 690 + 10 * (1 - ease((t - 0.75) / 0.6))), sub, font=f, fill=CREAM + (int(255 * k * ease((t - 0.75) / 0.6)),))
    return im

# ---------------------------------------------------------------- clock: a race time / number on top of footage
def number(t, dur, value, label, sub="", color="amber", pos="l"):
    on, off = colr(color); k = inout(t, dur, 0.4, 0.45)
    im = blank()
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 560, 1100, H), fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(120)); im.alpha_composite(fade(sh, k))
    c = clock(_roll(value, t, 0.75), 170, on, off)
    x = 110 if pos == "l" else W - c.width - 110
    im.alpha_composite(fade(c, k), (x - 20, 660 + int(10 * (1 - ease(t / 0.6)))))
    d = ImageDraw.Draw(im); ka = int(255 * k * ease((t - 0.45) / 0.45))
    tracked(d, (x, 880), label.upper(), mono(26, "SemiBold"), on + (ka,), track=0.22)
    if sub: tracked(d, (x, 922), sub.upper(), mono(21), CREAM + (int(ka * 0.85),), track=0.14)
    return im

# ---------------------------------------------------------------- quote card
def _wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if d.textlength(s, font=f) <= maxw: cur = s
        else: lines.append(cur); cur = w_
    return lines + [cur]
def quote(t, dur, text, who="", color="amber"):
    on, _ = colr(color); k = inout(t, dur, 0.5, 0.5)
    im = _vig(_scrim(205 * k), 0.55 * k); d = ImageDraw.Draw(im)
    f = quote_font(66 if len(text) < 110 else 58); lines = _wrap(d, "“" + text + "”", f, 1320); lh = f.size * 1.34
    y0 = H / 2 - len(lines) * lh / 2 - 30
    bar = ease((t - 0.1) / 0.6); d.line([(285, y0 + 10), (285, y0 + 10 + (len(lines) * lh - 20) * bar)], fill=on + (int(255 * k),), width=5)
    for i, ln in enumerate(lines):
        a = k * ease((t - 0.25 - i * 0.22) / 0.55)
        d.text((322 + 14 * (1 - a), y0 + i * lh), ln, font=f, fill=CREAM + (int(255 * a),))
    if who:
        a = k * ease((t - 0.45 - len(lines) * 0.22) / 0.5)
        tracked(d, (324, y0 + len(lines) * lh + 34), who.upper(), mono(23, "SemiBold"), on + (int(255 * a),), track=0.2)
    return im

# ---------------------------------------------------------------- name tag (soundbite speakers)
def iname(t, dur, nm, role="", where=""):
    k = inout(t, dur, 0.5, 0.5); im = blank(); d = ImageDraw.Draw(im)
    line2 = " · ".join(x for x in (role, where) if x)
    f = syne(52, 800); x, y = 96, 846; tw = d.textlength(nm, font=f)
    l2 = sum(d.textlength(c, font=mono(21)) for c in line2.upper()) + 0.16 * 21 * len(line2)
    wbox = (max(tw, l2) + 52) * ease(t / 0.55)
    d.rectangle((x - 22, y - 14, x - 22 + wbox, y + 124), fill=INK + (int(200 * k),))
    d.rectangle((x - 22, y - 14, x - 14, y + 124), fill=AMBER + (int(255 * k),))
    a = k * ease((t - 0.25) / 0.45)
    d.text((x + 12 * (1 - a), y), nm, font=f, fill=CREAM + (int(255 * a),))
    tracked(d, (x + 2, y + 78), line2.upper(), mono(21, "Medium"), AMBER + (int(255 * a),), track=0.16)
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

# ---------------------------------------------------------------- date / place stamp (top-left, mono)
def date(t, dur, text, sub="", color="amber"):
    on, _ = colr(color); k = inout(t, dur, 0.4, 0.5); im = blank(); d = ImageDraw.Draw(im)
    n = int(len(text) * ease(t / 0.9)); shown = text.upper()[:n]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 50, 900, 230), fill=(0, 0, 0, 150))
    im.alpha_composite(fade(sh.filter(ImageFilter.GaussianBlur(50)), k)); d = ImageDraw.Draw(im)
    d.rectangle((84, 92, 92, 92 + (84 if sub else 40)), fill=on + (int(255 * k),))
    tracked(d, (112, 92), shown, mono(30, "SemiBold"), CREAM + (int(255 * k),), track=0.14)
    if sub: tracked(d, (113, 148), sub.upper(), mono(21), on + (int(230 * k * ease((t - 0.7) / 0.4)),), track=0.14)
    return im

# ---------------------------------------------------------------- big word line (no stickers: clean type over a soft shade)
def title(t, dur, kicker, headline, color="amber"):
    on, _ = colr(color); k = inout(t, dur, 0.5, 0.5); im = blank()
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 600, 1300, H), fill=(0, 0, 0, 160))
    im.alpha_composite(fade(sh.filter(ImageFilter.GaussianBlur(110)), k)); d = ImageDraw.Draw(im)
    tracked(d, (112, 790), kicker.upper(), mono(24, "SemiBold"), on + (int(255 * k),), track=0.24)
    sz = 84
    while d.textlength(headline, font=syne(sz, 800)) > 1680 and sz > 44: sz -= 4
    f = syne(sz, 800); a = k * ease((t - 0.2) / 0.6)
    d.text((108 + 16 * (1 - a), 830), headline, font=f, fill=CREAM + (int(255 * a),))
    return im

# ---------------------------------------------------------------- soundbite subtitles (lower centre, phrase at a time)
def subs(t, dur, words, size=44):
    im = blank()
    if not words: return im
    f = syne(size, 600); d = ImageDraw.Draw(im)
    groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 44 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    txt = " ".join(x[0] for x in g); tw = d.textlength(txt, font=f); x = (W - tw) / 2; y = 930
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(shade).rounded_rectangle((x - 30, y - 16, x + tw + 30, y + size + 22), 10, fill=(0, 0, 0, 120))
    im.alpha_composite(shade.filter(ImageFilter.GaussianBlur(14)))
    for w_, s, e in g:
        a = 255 if t >= s - 0.05 else 120
        d.text((x, y), w_, font=f, fill=CREAM + (a,)); x += d.textlength(w_ + " ", font=f)
    return im

# ---------------------------------------------------------------- source credit (bottom-right)
def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); k = inout(t, dur, 0.3, 0.5)
    tracked(d, (W - 44, H - 50), text.upper(), mono(17), DIM + (int(215 * k),), track=0.08, anchor="r")
    return im

K.KINDS.update(chapter=chapter, number=number, quote=quote, iname=iname, name=name, date=date, title=title, subs=subs, source=source)
K.source = source

if __name__ == "__main__":   # style check: python3 nl_kinds.py OUTDIR BG.jpg
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    tests = [("chapter", 3, ("chapter", "20.47", "Ohio state meet · June 2, 1990", "The Kid From Dunbar")),
             ("chapter_red", 3, ("chapter", "2039", "First parole hearing", "The Other Clock", "red")),
             ("number", 3, ("number", "45.43", "World junior champion", "400 m · 1990")),
             ("quote", 4, ("quote", "It's a bitter pill to swallow when one of the chosen such as you falls so low.", "Judge John W. Kessler · Feb 12, 1999", "red")),
             ("iname", 3, ("iname", "Chris Nelloms", "Dunbar High School", "ESPN, 1990")),
             ("date", 3, ("date", "August 2, 1992", "Dayton, Ohio · about 2 a.m.", "red")),
             ("title", 3, ("title", "Track & Field News", "Best high school athlete in America")),
             ("subs", 3, ("subs", [("I", 0.0, 0.2), ("really", 0.2, 0.5), ("want", 0.5, 0.7), ("to", 0.7, 0.8), ("get", 0.8, 1.0), ("into", 1.0, 1.2), ("college.", 1.2, 1.6)]))]
    for nm, dur, spec in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](dur * 0.6, dur, *spec[1:])); fr.alpha_composite(source(1, 3, "ESPN · Keebler International, 1990"))
        fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
