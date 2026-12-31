"""Roy Martin "The Baton" overlay kinds for tools/modern.py render(): frame(t, dur, *args) -> RGBA 1920x1080.
Copper baton capsule + relay lane line carry every graphic. Instrument Serif (names, numbers, quotes) + Martian Mono
(small labels). Night navy shades, no boxes, no pills. Smooth eases only.
Import after modern: registers into modern.KINDS and replaces modern.source."""
import random, sys
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, "/home/user/YouTube-/projects/roy-martin")
from PIL import Image, ImageDraw, ImageFilter
import modern as K
from rmgfx import W, H, NAVY, COPPER, COPPER_D, BONE, STEEL, serif, mono, baton

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.45, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return c + (int(max(0, min(255, a))),)

_SH = {}
def _shade(box, blur, alpha):
    key = (box, blur)
    if key not in _SH:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); _SH[key] = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", (W, H), NAVY + (0,)); im.putalpha(_SH[key].point(lambda v: int(v * alpha))); return im
def _scrim(a): return Image.new("RGBA", (W, H), NAVY + (int(a),))

def _roll(text, t, settle=0.8, seed=3):
    rnd = random.Random(int(t * 24) * 17 + seed); out = []; n = sum(c.isdigit() for c in text); i = 0
    for c in text:
        if c.isdigit():
            done = t >= settle * (0.4 + 0.6 * i / max(1, n - 1)); i += 1; out.append(c if done else str(rnd.randint(0, 9)))
        else: out.append(c)
    return "".join(out)

def _tracked(d, xy, text, f, fill, track=0.12, anchor="l"):
    x, y = xy; sp = f.size * track
    tw = sum(d.textlength(c, font=f) for c in text) + sp * max(0, len(text) - 1)
    if anchor == "r": x -= tw
    elif anchor == "c": x -= tw / 2
    for c in text: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp

# ---------------------------------------------------------------- chapter: the relay leg card
def chapter(t, dur, leg, ttl, sub=""):
    k = inout(t, dur, 0.55, 0.6); im = _scrim(232 * k); d = ImageDraw.Draw(im)
    cx = W // 2; y = 400
    d.line((cx, 150, cx, 150 + 220 * ease((t - 0.05) / 0.8)), fill=A(STEEL, 120 * k), width=2)   # the lane
    bw = 220 * ease((t - 0.2) / 0.7); baton(d, cx - bw / 2, y - 24, bw, 16, prog=1.0) if bw > 16 else None
    a = 255 * k * ease((t - 0.35) / 0.5)
    _tracked(d, (cx, y + 22), leg.upper(), mono(24, 600), A(COPPER, a), 0.3, "c")
    f = serif(132); tw = d.textlength(ttl, font=f); a2 = 255 * k * ease((t - 0.55) / 0.6)
    d.text((cx - tw / 2, y + 70 + 14 * (1 - ease((t - 0.55) / 0.6))), ttl, font=f, fill=A(BONE, a2))
    if sub:
        f2 = serif(44, True); sw = d.textlength(sub, font=f2)
        d.text((cx - sw / 2, y + 232), sub, font=f2, fill=A(STEEL, 255 * k * ease((t - 0.85) / 0.6)))
    return im

# ---------------------------------------------------------------- number: a time / figure over footage
def number(t, dur, value, label, sub="", pos="l"):
    k = inout(t, dur, 0.4, 0.45); im = blank()
    im.alpha_composite(_shade((0, 600, 1150, H) if pos == "l" else (W - 1150, 600, W, H), 120, 0.75 * k))
    d = ImageDraw.Draw(im); f = serif(190, True); txt = _roll(value, t)
    tw = d.textlength(value, font=f); x = 110 if pos == "l" else W - 110 - tw
    baton(d, x + 4, 690, 130 * ease(t / 0.6) + 12, 12)
    d.text((x, 700 + 12 * (1 - ease(t / 0.6))), txt, font=f, fill=A(BONE, 255 * k))
    a = 255 * k * ease((t - 0.45) / 0.45)
    d.text((x + 6, 912), label, font=mono(25, 620), fill=A(COPPER, a))
    if sub: d.text((x + 6, 952), sub, font=mono(20, 460), fill=A(BONE, a * 0.8))
    return im

# ---------------------------------------------------------------- quote card
def _wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if d.textlength(s, font=f) <= maxw or not cur: cur = s
        else: lines.append(cur); cur = w_
    return lines + [cur]
def quote(t, dur, text, who="", tone=""):
    k = inout(t, dur, 0.5, 0.5); im = _scrim(200 * k); d = ImageDraw.Draw(im)
    f = serif(80 if len(text) < 100 else 68, True); lines = _wrap(d, "“" + text + "”", f, 1350); lh = f.size * 1.18
    y0 = H / 2 - len(lines) * lh / 2 - 20; x = 260
    bw = 120 * ease((t - 0.05) / 0.6); baton(d, x, y0 - 46, max(12, bw), 12)
    for i, ln in enumerate(lines):
        a = k * ease((t - 0.25 - i * 0.2) / 0.55)
        d.text((x + 16 * (1 - a), y0 + i * lh), ln, font=f, fill=A(BONE, 255 * a))
    if who:
        a = k * ease((t - 0.45 - len(lines) * 0.2) / 0.5)
        d.text((x + 4, y0 + len(lines) * lh + 30), who, font=mono(24, 560), fill=A(COPPER, 255 * a))
    return im

# ---------------------------------------------------------------- name tag (soundbite speakers)
def iname(t, dur, nm, role="", where=""):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 760, 1100, H), 90, 0.7 * k))
    d = ImageDraw.Draw(im); x, y = 110, 836
    baton(d, x, y - 28, 12 + 140 * ease(t / 0.6), 12)
    a = 255 * k * ease((t - 0.2) / 0.45)
    d.text((x + 12 * (1 - a / 255), y - 6), nm, font=serif(76), fill=A(BONE, a))
    l2 = " · ".join(x_ for x_ in (role, where) if x_)
    d.text((x + 3, y + 86), l2, font=mono(22, 500), fill=A(COPPER, a * 0.95))
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

# ---------------------------------------------------------------- date / place line (top-left, typed)
def date(t, dur, text, sub=""):
    k = inout(t, dur, 0.4, 0.5); im = blank(); im.alpha_composite(_shade((0, 40, 950, 240), 60, 0.65 * k)); d = ImageDraw.Draw(im)
    n = int(len(text) * ease(t / 0.9)); d.ellipse((96, 104, 112, 120), fill=A(COPPER, 255 * k))
    d.text((132, 90), text[:n], font=serif(54), fill=A(BONE, 255 * k))
    if sub: d.text((134, 158), sub, font=mono(21, 480), fill=A(COPPER, 230 * k * ease((t - 0.7) / 0.4)))
    return im

# ---------------------------------------------------------------- title line (kicker + headline, bottom-left)
def title(t, dur, kicker, headline):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 640, 1400, H), 110, 0.75 * k)); d = ImageDraw.Draw(im)
    baton(d, 112, 772, 12 + 110 * ease(t / 0.6), 12)
    d.text((112, 800), kicker, font=mono(24, 600), fill=A(COPPER, 255 * k))
    sz = 92
    while d.textlength(headline, font=serif(sz)) > 1650 and sz > 48: sz -= 4
    a = k * ease((t - 0.2) / 0.6)
    d.text((108 + 16 * (1 - a), 838), headline, font=serif(sz), fill=A(BONE, 255 * a))
    return im

# ---------------------------------------------------------------- the record ledger (relay lane of record holders)
def ledger(t, dur, rows, ttl="National high school record · 200m"):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((W - 1050, 0, W, H), 140, 0.85 * k))
    d = ImageDraw.Draw(im); x0, y0, gap = 1060, 280, 220; prog = ease((t - 0.2) / (0.9 * len(rows)))
    d.text((x0 - 20, y0 - 150), ttl, font=serif(46, True), fill=A(BONE, 255 * k))
    d.line((x0, y0 + 30, x0, y0 + 30 + gap * (len(rows) - 1) * prog), fill=A(STEEL, 150 * k), width=2)
    for i, (yr, nm, tm, note, hot) in enumerate(rows):
        a = k * max(0.0, min(1.0, (t - 0.25 - i * 0.7) / 0.5))
        if a <= 0: continue
        y = y0 + i * gap; c = COPPER if hot else STEEL
        d.ellipse((x0 - 11, y + 19, x0 + 11, y + 41), fill=A(c, 255 * a))
        d.text((x0 + 44, y - 8), yr, font=mono(22, 500), fill=A(STEEL, 255 * a))
        d.text((x0 + 44, y + 18), nm, font=serif(82), fill=A(BONE, 255 * a * (1 if hot else 0.62)))
        nw = d.textlength(nm, font=serif(82))
        d.text((x0 + 44 + nw + 30, y + 18), tm, font=serif(82, True), fill=A(c, 255 * a))
        if note: d.text((x0 + 46, y + 120), note, font=mono(20, 460), fill=A(c, 230 * a))
    return im

# ---------------------------------------------------------------- soundbite subtitles
def subs(t, dur, words, size=46, y=938):
    im = blank()
    if not words: return im
    f = serif(size); d = ImageDraw.Draw(im); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 46 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    txt = " ".join(x[0] for x in g); tw = d.textlength(txt, font=f); x = (W - tw) / 2
    im.alpha_composite(_shade((int(x - 40), y - 10, int(x + tw + 40), y + size + 24), 22, 0.6)); d = ImageDraw.Draw(im)
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(BONE, 255 if t >= s - 0.05 else 125)); x += d.textlength(w_ + " ", font=f)
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); k = inout(t, dur, 0.3, 0.5)
    _tracked(d, (W - 44, H - 48), text, mono(16, 420), A(BONE, 170 * k), 0.04, "r")
    return im

K.KINDS.update(chapter=chapter, number=number, quote=quote, iname=iname, name=name, date=date, title=title, subs=subs, source=source, ledger=ledger)
K.source = source

if __name__ == "__main__":   # style check: python3 rm_kinds.py OUTDIR BG.jpg
    import os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    tests = [("chapter", 3, ("chapter", "Leg 1 · 1981–1985", "The Robot", "Roosevelt High School, Dallas")),
             ("number", 3, ("number", "20.13", "National high school record · 200m", "UIL state meet, Austin · May 1985")),
             ("quote", 4, ("quote", "You knew first place was gone. You tried to beat out the other guys for second.", "Michael Johnson")),
             ("iname", 3, ("iname", "Earnest James", "Roosevelt High School coach", "TTFCA Hall of Fame, 2013")),
             ("date", 3, ("date", "June 1984", "U.S. Olympic Trials · Los Angeles")),
             ("title", 3, ("title", "Track & Field News", "High school athlete of the year, 1984 and 1985")),
             ("ledger", 4, ("ledger", [("1985", "Roy Martin", "20.13", "Roosevelt HS · stood 31 years", 1), ("2016", "Noah Lyles", "20.09", "T.C. Williams HS", 0), ("2026", "Tate Taylor", "19.75", "", 0)])),
             ("subs", 3, ("subs", [("They", 0.0, 0.2), ("took", 0.2, 0.5), ("everything.", 0.5, 1.6)]))]
    for nm, dur, spec in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](dur * 0.7, dur, *spec[1:])); fr.alpha_composite(source(1, 3, "Fox 4 KDFW Dallas · June 2024"))
        fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
