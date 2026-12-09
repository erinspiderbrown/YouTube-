"""Sydney McLaughlin identity, "Her Own Footage" (approved style frame, 9 Dec 2026).
Her own uploads are the evidence: case-file chapter cards on an upload timeline with a rose playhead, REC chips on
her phone video, big Playfair italic quotes with the hardest line in rose, IBM Plex Mono labels.
Palette: ink #0B0B0E, paper #EDE6DC, rec-rose #E2475C, steel #8A93A3. No boxes, no pills, smooth eases only.
Import after modern: registers into modern.KINDS and replaces modern.source."""
import random, sys
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import modern as K

W, H = 1920, 1080
INK, PAPER, ROSE, STEEL = (11, 11, 14), (237, 230, 220), (226, 71, 92), (138, 147, 163)
FD = "/home/user/YouTube-/tools/fonts/"
_fc = {}
def _f(n, s):
    k = (n, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + n, int(s))
    return _fc[k]
def play(s, italic=True, black=False): return _f("PlayfairDisplay-Black.ttf" if black else ("PlayfairDisplay-BoldItalic.ttf" if italic else "PlayfairDisplay-Black.ttf"), s)
def mono(s, med=False): return _f("IBMPlexMono-Medium.ttf" if med else "IBMPlexMono-Regular.ttf", s)

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.45, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return c + (int(max(0, min(255, a))),)

_SH = {}
def _shade(box, blur, alpha):
    key = (box, blur)
    if key not in _SH:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); _SH[key] = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", (W, H), INK + (0,)); im.putalpha(_SH[key].point(lambda v: int(v * alpha))); return im
def _scrim(a): return Image.new("RGBA", (W, H), INK + (int(a),))

def _tracked(d, xy, text, f, fill, track=0.08, anchor="l"):
    x, y = xy; sp = f.size * track
    tw = sum(d.textlength(c, font=f) for c in text) + sp * max(0, len(text) - 1)
    if anchor == "r": x -= tw
    elif anchor == "c": x -= tw / 2
    for c in text: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp
    return tw

def _wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if d.textlength(s, font=f) <= maxw or not cur: cur = s
        else: lines.append(cur); cur = w_
    return lines + [cur]

def _roll(text, t, settle=0.8, seed=5):
    rnd = random.Random(int(t * 24) * 31 + seed); out = []; n = sum(c.isdigit() for c in text); i = 0
    for c in text:
        if c.isdigit():
            done = t >= settle * (0.4 + 0.6 * i / max(1, n - 1)); i += 1; out.append(c if done else str(rnd.randint(0, 9)))
        else: out.append(c)
    return "".join(out)

YEARS = list(range(2016, 2027))
def _timeline(d, y, x0, x1, year, k, t):
    """Upload timeline with a rose playhead that glides to `year` (float)."""
    d.line((x0, y, x0 + (x1 - x0) * ease(t / 0.9), y), fill=A(PAPER, 200 * k), width=1)
    span = (x1 - x0) / (len(YEARS) - 1)
    for i, yv in enumerate(YEARS):
        a = k * ease((t - 0.1 - i * 0.04) / 0.4); tx = x0 + i * span
        d.line((tx, y - 7, tx, y + 7), fill=A(PAPER, 230 * a), width=2)
        d.text((tx - 22, y + 14), str(yv), font=mono(17), fill=A(STEEL, 255 * a))
    if year is not None:
        p = ease((t - 0.3) / 1.1); tx = x0 + ((year - YEARS[0]) * p) * span
        d.line((tx, y - 24, tx, y + 7), fill=A(ROSE, 255 * k), width=3); d.ellipse((tx - 7, y - 32, tx + 7, y - 18), fill=A(ROSE, 255 * k))

# ---------------------------------------------------------------- chapter: the case file card
def chapter(t, dur, num, ttl, sub="", year=None):
    k = inout(t, dur, 0.55, 0.6); im = _scrim(150 * k)
    im.alpha_composite(_shade((0, 560, W, H), 160, 0.9 * k)); d = ImageDraw.Draw(im)
    x0 = 140; a1 = 255 * k * ease((t - 0.15) / 0.5)
    _tracked(d, (x0, 640), f"FILE {num} / 06", mono(24, True), A(ROSE, a1), 0.06)
    a2 = k * ease((t - 0.35) / 0.6); f = play(150, black=True)
    d.text((x0 - 6 + 18 * (1 - a2), 676), ttl, font=f, fill=A(PAPER, 255 * a2))
    if sub: _tracked(d, (x0, 880), sub.upper(), mono(24), A(STEEL, 255 * k * ease((t - 0.6) / 0.5)), 0.05)
    _timeline(d, 960, x0, W - 140, year, k, t)
    return im

# ---------------------------------------------------------------- number: a time / figure
def number(t, dur, value, label, sub="", pos="l"):
    k = inout(t, dur, 0.4, 0.45); im = blank()
    im.alpha_composite(_shade((0, 560, 1150, H) if pos == "l" else (W - 1150, 560, W, H), 120, 0.8 * k))
    d = ImageDraw.Draw(im); f = play(190); txt = _roll(value, t)
    tw = d.textlength(value, font=f); x = 120 if pos == "l" else W - 120 - tw
    d.line((x + 4, 700, x + 4 + 120 * ease(t / 0.6), 700), fill=A(ROSE, 255 * k), width=3)
    d.text((x, 708 + 12 * (1 - ease(t / 0.6))), txt, font=f, fill=A(PAPER, 255 * k))
    a = 255 * k * ease((t - 0.45) / 0.45)
    _tracked(d, (x + 6, 930), label.upper(), mono(23, True), A(ROSE, a), 0.05)
    if sub: _tracked(d, (x + 6, 966), sub.upper(), mono(19), A(STEEL, a), 0.05)
    return im

# ---------------------------------------------------------------- quote: big italic serif, last line(s) in rose
def quote(t, dur, text, who="", hot=""):
    """hot: the tail of `text` (exact substring) drawn in rose."""
    k = inout(t, dur, 0.5, 0.5); im = _scrim(185 * k); d = ImageDraw.Draw(im)
    f = play(74 if len(text) < 110 else 62); lh = f.size * 1.24
    full = "“" + text + "”"; cut = len(full) - len(hot) - 1 if hot and text.endswith(hot) else len(full)
    cold_w = full[:cut].split(); lines = _wrap(d, full, f, 1380)
    y0 = H / 2 - len(lines) * lh / 2 - 10; x = 250
    _tracked(d, (x + 2, y0 - 70), "IN HER OWN WORDS" if not who.startswith("Andre") else "IN HIS OWN WORDS", mono(21, True), A(STEEL, 230 * k), 0.08)
    d.line((x + 2, y0 - 30, x + 2 + 110 * ease((t - 0.05) / 0.6), y0 - 30), fill=A(ROSE, 255 * k), width=3)
    nw = 0
    for i, ln in enumerate(lines):
        a = k * ease((t - 0.25 - i * 0.18) / 0.55); xx = x + 16 * (1 - a)
        for w_ in ln.split():
            col = PAPER if nw < len(cold_w) else ROSE; nw += 1
            d.text((xx, y0 + i * lh), w_, font=f, fill=A(col, 255 * a)); xx += d.textlength(w_ + " ", font=f)
    if who:
        a = k * ease((t - 0.45 - len(lines) * 0.18) / 0.5)
        _tracked(d, (x + 4, y0 + len(lines) * lh + 30), who.upper(), mono(22), A(STEEL, 255 * a), 0.06)
    return im

# ---------------------------------------------------------------- name tag (soundbite speakers)
def iname(t, dur, nm, role="", where=""):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 760, 1100, H), 90, 0.75 * k))
    d = ImageDraw.Draw(im); x, y = 120, 838
    d.line((x, y - 22, x + 12 + 110 * ease(t / 0.6), y - 22), fill=A(ROSE, 255 * k), width=3)
    a = 255 * k * ease((t - 0.2) / 0.45)
    d.text((x + 12 * (1 - a / 255), y - 10), nm, font=play(68), fill=A(PAPER, a))
    l2 = "  ·  ".join(x_ for x_ in (role, where) if x_)
    _tracked(d, (x + 3, y + 80), l2.upper(), mono(20), A(STEEL, a * 0.95), 0.05)
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

# ---------------------------------------------------------------- date stamp (top-left, typed like a file timestamp)
def date(t, dur, text, sub=""):
    k = inout(t, dur, 0.4, 0.5); im = blank(); im.alpha_composite(_shade((0, 40, 950, 240), 60, 0.7 * k)); d = ImageDraw.Draw(im)
    n = int(len(text) * ease(t / 0.9)); d.ellipse((100, 112, 114, 126), fill=A(ROSE, 255 * k * (0.55 + 0.45 * (int(t * 2) % 2 == 0))))
    d.text((134, 88), text[:n], font=play(56), fill=A(PAPER, 255 * k))
    if sub: _tracked(d, (136, 166), sub.upper(), mono(20), A(STEEL, 240 * k * ease((t - 0.7) / 0.4)), 0.05)
    return im

# ---------------------------------------------------------------- title line (kicker + headline, bottom-left)
def title(t, dur, kicker, headline):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 640, 1400, H), 110, 0.8 * k)); d = ImageDraw.Draw(im)
    d.line((122, 790, 122 + 12 + 100 * ease(t / 0.6), 790), fill=A(ROSE, 255 * k), width=3)
    _tracked(d, (122, 806), kicker.upper(), mono(23, True), A(STEEL, 255 * k), 0.06)
    sz = 84
    while d.textlength(headline, font=play(sz)) > 1650 and sz > 46: sz -= 4
    a = k * ease((t - 0.2) / 0.6)
    d.text((118 + 16 * (1 - a), 846), headline, font=play(sz), fill=A(PAPER, 255 * a))
    return im

# ---------------------------------------------------------------- REC chip for her phone videos
def rec(t, dur, start=0.0, label=""):
    im = blank(); d = ImageDraw.Draw(im); k = inout(t, dur, 0.3, 0.3)
    on = (int(t * 1.6) % 2 == 0)
    x, y = 748, 46
    d.ellipse((x, y + 6, x + 18, y + 24), fill=A(ROSE, 255 * k * (1 if on else 0.35)))
    s = start + t; tc = f"REC  {int(s // 60):02d}:{int(s % 60):02d}"
    _tracked(d, (x + 32, y), tc, mono(26, True), A(PAPER, 235 * k), 0.04)
    if label: _tracked(d, (x + 2, y + 44), label.upper(), mono(18), A(STEEL, 220 * k), 0.05)
    return im

# ---------------------------------------------------------------- the upload log (her channel going quiet)
def uploads(t, dur, dates, ttl="Sydney McLaughlin · YouTube uploads"):
    """dates: list of decimal years, one dot per upload."""
    k = inout(t, dur, 0.5, 0.5); im = _scrim(205 * k); d = ImageDraw.Draw(im)
    x0, x1, y = 160, W - 160, 640
    _tracked(d, (x0, 260), "FILE 04 / 06  ·  UPLOAD LOG", mono(22, True), A(ROSE, 255 * k), 0.06)
    d.text((x0 - 4, 296), ttl, font=play(76), fill=A(PAPER, 255 * k * ease((t - 0.15) / 0.5)))
    _timeline(d, y, x0, x1, None, k, t)
    span = (x1 - x0) / (len(YEARS) - 1); rnd = random.Random(7); stack = {}
    for i, yr in enumerate(sorted(dates)):
        a = k * ease((t - 0.5 - i * 0.07) / 0.25)
        if a <= 0: continue
        bx = round((yr - YEARS[0]) * span / 14); stack[bx] = stack.get(bx, 0) + 1
        cx = x0 + (yr - YEARS[0]) * span; cy = y - 40 - (stack[bx] - 1) * 30
        c = ROSE if yr >= 2022.35 else PAPER
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=A(c, 255 * a))
    wed = x0 + (2022.34 - YEARS[0]) * span; a = k * ease((t - 1.2) / 0.5)
    for yy in range(y - 330, y + 10, 14): d.line((wed, yy, wed, yy + 7), fill=A(STEEL, 200 * a), width=2)
    _tracked(d, (wed + 14, y - 330), "MAY 5, 2022 · MARRIED", mono(20, True), A(STEEL, 255 * a), 0.05)
    return im

# ---------------------------------------------------------------- soundbite subtitles
def subs(t, dur, words, size=44, y=944):
    im = blank()
    if not words: return im
    f = _f("PlayfairDisplay-BoldItalic.ttf", size); d = ImageDraw.Draw(im); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 48 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    txt = " ".join(x[0] for x in g); tw = d.textlength(txt, font=f); x = (W - tw) / 2
    im.alpha_composite(_shade((int(x - 50), y - 14, int(x + tw + 50), y + size + 26), 24, 0.62)); d = ImageDraw.Draw(im)
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(PAPER, 255 if t >= s - 0.05 else 120)); x += d.textlength(w_ + " ", font=f)
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); k = inout(t, dur, 0.3, 0.5)
    _tracked(d, (W - 44, H - 46), text, mono(16), A(PAPER, 165 * k), 0.03, "r")
    return im

K.KINDS.update(chapter=chapter, number=number, quote=quote, iname=iname, name=name, date=date, title=title, subs=subs, source=source,
               rec=rec, uploads=uploads)
K.source = source

if __name__ == "__main__":   # style check: python3 sm_kinds.py OUTDIR BG.jpg
    import os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    tests = [("chapter", 3, ("chapter", "02", "The Vlog Years", "YouTube · weekly uploads · 2019", 2019.4)),
             ("number", 3, ("number", "47.78", "400m flat · 2nd fastest ever", "September 2025")),
             ("quote", 5, ("quote", "The people I thought would be the most excited for me literally almost didn't even care.", "Sydney McLaughlin · June 2021", "literally almost didn't even care.")),
             ("iname", 3, ("iname", "Andre Levrone", "her husband", "Clearly Reformed podcast")),
             ("date", 3, ("date", "May 5, 2022", "Married · age 22")),
             ("title", 3, ("title", "Far Beyond Gold · 2024", "Her parents were against it at first")),
             ("rec", 3, ("rec", 101.0, "her own video · 3 days after the world record")),
             ("uploads", 4, ("uploads", [2019.1, 2019.2, 2019.3, 2019.5, 2019.6, 2019.7, 2019.8, 2020.1, 2020.4, 2022.6, 2023.5, 2026.6])),
             ("subs", 3, ("subs", [("It", 0.0, 0.2), ("hurts.", 0.2, 0.5), ("I'm", 0.6, 0.8), ("still", 0.8, 1.0), ("hurt.", 1.0, 1.6)]))]
    for nm, dur, spec in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](dur * 0.7, dur, *spec[1:])); fr.alpha_composite(source(1, 3, "Ready Set Go podcast · 2025"))
        fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
