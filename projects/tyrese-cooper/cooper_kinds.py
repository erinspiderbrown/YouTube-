"""Tyrese Cooper identity, "PHOTO FINISH" (11 Dec 2026).
The camera that timed him becomes the camera that caught him. The rise is seen through photo-finish strips (real slit-scans of
his races) with a hundredths scale and a scan line; the fall is the same scan line reading his federal court file
(US v. Tyrese Cooper, 1:21-cr-20173-RNS) and surveillance-style timestamps.
Palette: ink navy #0B1220, bone #EAE4D8, Miami teal #33C3B0 (rise), docket rust #B8452F (fall), steel #8796A8.
Type: Syne ExtraBold heads, IBM Plex Mono data, Fraunces Italic quotes. No pills, no glass boxes, smooth eases only.
Import after modern: registers into modern.KINDS and replaces modern.source."""
import math, random, sys, os
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np
import modern as K

W, H = 1920, 1080
P = os.path.dirname(os.path.abspath(__file__))
INK, BONE, TEAL, RUST, STEEL = (11, 18, 32), (234, 228, 216), (51, 195, 176), (184, 69, 47), (135, 150, 168)
FD = "/home/user/YouTube-/tools/fonts/"
_fc = {}
def _f(n, s, axes=None):
    k = (n, int(s), axes)
    if k not in _fc:
        f = ImageFont.truetype(FD + n, int(s))
        if axes:
            try: f.set_variation_by_axes(list(axes))
            except Exception: pass
        _fc[k] = f
    return _fc[k]
def syne(s, w=800): return _f("Syne[wght].ttf", s, (w,))
def mono(s, w="Medium"): return _f(f"IBMPlexMono-{w}.ttf", s)
def ital(s): return _f("Fraunces-Italic.ttf", s)

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def sm(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def inout(t, dur, a=0.45, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return c + (int(max(0, min(255, a))),)
def acc(fall): return RUST if fall else TEAL

_SH = {}
def _shade(box, blur, alpha, col=INK):
    key = (box, blur)
    if key not in _SH:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); _SH[key] = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", (W, H), col + (0,)); im.putalpha(_SH[key].point(lambda v: int(v * alpha))); return im
def _scrim(a, col=INK): return Image.new("RGBA", (W, H), col + (int(a),))

def _tracked(d, xy, text, f, fill, track=0.06, anchor="l"):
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
    rnd = random.Random(int(t * 30) * 31 + seed); out = []; n = sum(c.isdigit() for c in text); i = 0
    for c in text:
        if c.isdigit():
            done = t >= settle * (0.35 + 0.65 * i / max(1, n - 1)); i += 1; out.append(c if done else str(rnd.randint(0, 9)))
        else: out.append(c)
    return "".join(out)

# ---------------------------------------------------------------- photo-finish strip (real slit-scan of his races)
_ST = {}
def strip_bg(name, fall=False):
    """Full-frame graded strip (2x wide so it can drift)."""
    key = (name, fall)
    if key not in _ST:
        im = Image.open(f"{P}/strips/{name}.png").convert("RGB")
        im = im.resize((int(im.width * H / im.height), H), Image.LANCZOS)
        if im.width < 2 * W: im = im.resize((2 * W, H), Image.LANCZOS)
        im = ImageEnhance.Color(im).enhance(0.15 if fall else 0.55)
        a = np.asarray(im).astype(np.float32) / 255
        tint = np.array(RUST if fall else TEAL, np.float32) / 255
        a = a * 0.42 + (a.mean(2, keepdims=True) * tint) * 0.18           # dark, tinted
        a = a * np.linspace(0.55, 1.0, H)[:, None, None] ** 0.5
        _ST[key] = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).convert("RGBA")
    return _ST[key]

def scale_ticks(d, y, x0, x1, t, col, alpha, start=0.0, step=0.01, every=10, label=True):
    """hundredths scale like the bottom of a photo-finish print"""
    n = int((x1 - x0) / 12); off = (t * 60) % 12
    for i in range(n + 2):
        x = x0 + i * 12 - off
        if x < x0 or x > x1: continue
        k = int(i + t * 5)
        big = k % every == 0
        d.line((x, y, x, y + (18 if big else 8)), fill=A(col, alpha * (1 if big else 0.55)), width=1)
        if big and label: d.text((x + 4, y + 20), f"{start + k * step:05.2f}", font=mono(13), fill=A(col, alpha * 0.8))

def scanline(im, x, col, alpha):
    d = ImageDraw.Draw(im)
    for w_, a in ((22, 0.08), (10, 0.18), (3, 0.6), (1, 1.0)):
        d.rectangle((x - w_ // 2, 0, x + w_ // 2, H), fill=A(col, alpha * a))

# ---------------------------------------------------------------- chapter: photo-finish print
def chapter(t, dur, num, ttl, sub="", fall=False, strip="s4523", total="05"):
    k = inout(t, dur, 0.6, 0.6); c = acc(fall)
    bg = strip_bg(strip, fall); x0 = int((bg.width - W) * sm(t / max(dur, 0.1)) * 0.35)
    im = bg.crop((x0, 0, x0 + W, H)).copy(); im.putalpha(int(255 * k))
    im.alpha_composite(_shade((0, 300, 1300, 860), 160, 0.85 * k))
    d = ImageDraw.Draw(im)
    sx = W * (1.08 - 0.9 * ease((t - 0.1) / 1.6)); scanline(im, sx, c, 200 * k)
    d.line((0, 96, W, 96), fill=A(BONE, 50 * k)); d.line((0, H - 120, W, H - 120), fill=A(BONE, 50 * k))
    _tracked(d, (120, 58), "PHOTO FINISH" if not fall else "CASE 1:21-CR-20173-RNS", mono(17, "SemiBold"), A(c, 230 * k), 0.14)
    _tracked(d, (W - 120, 58), f"PART {num} / {total}", mono(17), A(BONE, 200 * k), 0.14, "r")
    scale_ticks(d, H - 112, 0, W, t, BONE, 150 * k, start=0.0 if not fall else 2020.0)
    a1 = k * ease((t - 0.25) / 0.7)
    d.text((112, 360), num, font=syne(150, 800), fill=A(c, 255 * a1))
    a2 = k * ease((t - 0.45) / 0.7); f = syne(104, 800)
    while d.textlength(ttl, font=f) > 1500 and f.size > 60: f = syne(f.size - 6, 800)
    # title revealed by the scan line: only the part left of a moving edge is drawn
    edge = 112 + (d.textlength(ttl, font=f) + 40) * ease((t - 0.45) / 1.0)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(txt).text((112, 530), ttl, font=f, fill=A(BONE, 255 * a2))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 0, int(edge), H), fill=255)
    txt.putalpha(Image.composite(txt.split()[3], Image.new("L", (W, H), 0), m)); im.alpha_composite(txt)
    if ease((t - 0.45) / 1.0) < 1: d.line((edge, 520, edge, 660), fill=A(c, 255 * a2), width=3)
    if sub: _tracked(d, (118, 680), sub.upper(), mono(22), A(STEEL, 255 * k * ease((t - 0.9) / 0.5)), 0.08)
    return im

# ---------------------------------------------------------------- number: a timing readout printed by the scan line
def number(t, dur, value, label, sub="", pos="l", fall=False):
    k = inout(t, dur, 0.4, 0.45); c = acc(fall); im = blank()
    im.alpha_composite(_shade((0, 560, 1250, H) if pos == "l" else (W - 1250, 560, W, H), 120, 0.85 * k))
    d = ImageDraw.Draw(im); f = mono(156, "SemiBold"); txt = _roll(value, t, 0.9)
    tw = d.textlength(value, font=f); x = 120 if pos == "l" else W - 120 - tw
    _tracked(d, (x + 6, 700), ("OFFICIAL  ·  " if not fall else "") + label.upper(), mono(20, "SemiBold"), A(c, 255 * k * ease((t - 0.15) / 0.4)), 0.08)
    d.text((x, 735 + 10 * (1 - ease(t / 0.6))), txt, font=f, fill=A(BONE, 255 * k))
    scale_ticks(d, 930, x, x + max(tw, 520), t, BONE, 120 * k, label=False)
    if sub: _tracked(d, (x + 6, 966), sub.upper(), mono(19), A(STEEL, 240 * k * ease((t - 0.5) / 0.45)), 0.06)
    sx = x - 30 + (tw + 80) * ease(t / 0.9)
    if t < 1.1: scanline(im, sx, c, 230 * k * (1 - ease((t - 0.8) / 0.3)))
    return im

# ---------------------------------------------------------------- splits: times dropping onto a photo-finish scale
def splits(t, dur, items, lo, hi, label, fall=False):
    """items: [(time_str, value_float, caption, hot?)]; scale from lo to hi seconds; hot ones in rust."""
    k = inout(t, dur, 0.5, 0.5); im = _scrim(205 * k); d = ImageDraw.Draw(im); x0, x1, y = 180, W - 180, 640
    _tracked(d, (x0, 300), label.upper(), mono(21, "SemiBold"), A(TEAL, 255 * k), 0.1)
    d.line((x0, y, x0 + (x1 - x0) * ease(t / 0.8), y), fill=A(BONE, 200 * k), width=2)
    v = lo
    while v <= hi + 1e-6:
        x = x0 + (x1 - x0) * (v - lo) / (hi - lo); big = abs(v * 2 - round(v * 2)) < 1e-6
        d.line((x, y, x, y + (22 if big else 10)), fill=A(BONE, (160 if big else 80) * k), width=1)
        if big: d.text((x - 22, y + 30), f"{v:.1f}", font=mono(16), fill=A(STEEL, 220 * k))
        v = round(v + 0.1, 2)
    for i, (ts, val, cap, hot) in enumerate(items):
        a = ease((t - 0.6 - i * 0.7) / 0.45)
        if a <= 0: continue
        x = x0 + (x1 - x0) * (val - lo) / (hi - lo); col = RUST if hot else TEAL; yy = y - 40 - 70 * (i % 2)
        d.line((x, yy + 30, x, y), fill=A(col, 255 * a * k), width=3)
        d.text((x - 6, yy - 70 + 16 * (1 - a)), ts, font=mono(54, "SemiBold"), fill=A(BONE, 255 * a * k))
        _tracked(d, (x - 4, yy - 6), cap.upper(), mono(16), A(col, 255 * a * k), 0.06)
    return im

# ---------------------------------------------------------------- docket: the court file, read by the scanner
_DOC = {}
def _doc(page):
    if page not in _DOC: _DOC[page] = Image.open(f"{P}/docs/{page}.png").convert("RGBA")
    return _DOC[page]
def docket(t, dur, page, hl=(), header="", pts=True, focus=None, zoom=1.35):
    """page: docs/<page>.png (150 dpi); hl: [(x0,y0,x1,y1)] line boxes in PDF points (from pdftotext -bbox);
    the camera pushes in toward focus (points) while a scanner bar sweeps the page and highlights the lines in rust."""
    k = inout(t, dur, 0.6, 0.6); s = 150 / 72 if pts else 1.0
    pg = _doc(page).copy(); pw, ph = pg.size
    sy = ph * ease((t - 0.2) / 1.6)
    hl_l = Image.new("RGBA", pg.size, (0, 0, 0, 0)); hd = ImageDraw.Draw(hl_l)
    for i, (a0, b0, a1, b1) in enumerate(hl):
        X0, Y0, X1, Y1 = a0 * s - 8, b0 * s - 7, a1 * s + 8, b1 * s + 7
        p = ease((t - 1.0 - i * 0.35) / 0.6) if sy > Y1 else 0
        if p > 0:
            hd.rectangle((X0, Y0, X0 + (X1 - X0) * p, Y1), fill=RUST + (64,))
            hd.line((X0, Y1 + 3, X0 + (X1 - X0) * p, Y1 + 3), fill=RUST + (235,), width=3)
    if t < 2.0: hd.rectangle((0, sy - 3, pw, sy + 3), fill=TEAL + (int(170 * (1 - ease((t - 1.6) / 0.4))),))
    pg.alpha_composite(hl_l)
    fx, fy = ((focus[0] * s, focus[1] * s) if focus else (pw / 2, ph * 0.45))
    u = sm(t / dur); z = 1150 / pw * (1 + (zoom - 1) * u)
    pr = pg.resize((int(pw * z), int(ph * z)), Image.BICUBIC)
    ax, ay = pw / 2 + (fx - pw / 2) * u, ph * 0.42 + (fy - ph * 0.42) * u
    cx, cy = W * 0.56 - (ax * z - pr.width / 2), H * 0.56 - (ay * z - pr.height / 2)
    im = _scrim(255 * k)
    im.alpha_composite(_shade((int(cx - pr.width / 2) + 20, int(cy - pr.height / 2) + 30, int(cx + pr.width / 2) + 30, int(cy + pr.height / 2) + 40), 40, 0.9 * k, (0, 0, 0)))
    pr = pr.rotate(-1.0, resample=Image.BICUBIC, expand=True); pr.putalpha(pr.split()[3].point(lambda v: int(v * k * 0.97)))
    im.alpha_composite(pr, (int(cx - pr.width / 2), int(cy - pr.height / 2)))
    vig = _shade((0, 0, W, 170), 50, 0.95 * k); im.alpha_composite(vig); im.alpha_composite(_shade((0, H - 120, W, H), 50, 0.8 * k))
    d = ImageDraw.Draw(im)
    if header:
        d = ImageDraw.Draw(im)
        _tracked(d, (120, 60), "UNITED STATES v. TYRESE COOPER", mono(20, "SemiBold"), A(RUST, 255 * k), 0.12)
        _tracked(d, (W - 120, 60), header.upper(), mono(18), A(BONE, 220 * k), 0.1, "r")
    return im

# ---------------------------------------------------------------- stamp: surveillance timestamp (fall) / meet stamp (rise)
def date(t, dur, text, sub="", fall=False, cam=""):
    k = inout(t, dur, 0.35, 0.5); im = blank(); im.alpha_composite(_shade((0, 30, 1100, 240), 70, 0.75 * k)); d = ImageDraw.Draw(im)
    c = acc(fall)
    if fall:
        blink = 1 if int(t * 2) % 2 == 0 else 0.25
        d.ellipse((104, 90, 122, 108), fill=A(RUST, 255 * k * blink))
        _tracked(d, (136, 86), (cam or "REC") .upper(), mono(18, "SemiBold"), A(BONE, 230 * k), 0.12)
    else:
        d.line((104, 99, 124, 99), fill=A(c, 255 * k), width=3); _tracked(d, (136, 86), "MEET", mono(18, "SemiBold"), A(c, 230 * k), 0.12)
    n = int(len(text) * ease(t / 0.8)); d.text((100, 118), text[:n], font=mono(50, "SemiBold"), fill=A(BONE, 255 * k))
    if sub: _tracked(d, (104, 190), sub.upper(), mono(19), A(STEEL, 240 * k * ease((t - 0.6) / 0.4)), 0.06)
    return im

# ---------------------------------------------------------------- quote: Fraunces italic over ink, hot tail in accent
def quote(t, dur, text, who="", hot="", kicker="ON THE RECORD", fall=True):
    k = inout(t, dur, 0.5, 0.5); im = _scrim(205 * k); d = ImageDraw.Draw(im); c = acc(fall)
    f = ital(100 if len(text) < 60 else (84 if len(text) < 110 else 68)); lh = f.size * 1.14
    full = "“" + text + "”"; ncold = len((full[:len(full) - len(hot) - 1] if hot and text.endswith(hot) else full).split())
    lines = _wrap(d, full, f, 1440); y0 = H / 2 - len(lines) * lh / 2; x = 230
    _tracked(d, (x + 2, y0 - 84), kicker, mono(20, "SemiBold"), A(c, 235 * k), 0.12)
    d.line((x - 40, y0 - 10, x - 40, y0 - 10 + (len(lines) * lh) * ease((t - 0.1) / 0.8)), fill=A(c, 255 * k), width=3)
    nw = 0
    for i, ln in enumerate(lines):
        a = k * ease((t - 0.25 - i * 0.2) / 0.6); xx = x + 14 * (1 - a)
        for w_ in ln.split():
            col = BONE if nw < ncold else c; nw += 1
            d.text((xx, y0 + i * lh), w_, font=f, fill=A(col, 255 * a)); xx += d.textlength(w_ + " ", font=f)
    if who:
        a = k * ease((t - 0.5 - len(lines) * 0.2) / 0.5)
        _tracked(d, (x + 4, y0 + len(lines) * lh + 36), who.upper(), mono(19), A(STEEL, 240 * a), 0.08)
    return im

# ---------------------------------------------------------------- name tag (soundbite speakers)
def iname(t, dur, nm, role="", where="", fall=False):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 770, 1150, H), 90, 0.8 * k))
    d = ImageDraw.Draw(im); x, y = 120, 840; c = acc(fall)
    d.line((x, y - 30, x, y - 30 + 140 * ease(t / 0.6)), fill=A(c, 255 * k), width=3)
    a = 255 * k * ease((t - 0.2) / 0.45)
    d.text((x + 26 + 10 * (1 - a / 255), y - 30), nm, font=syne(58, 700), fill=A(BONE, a))
    l2 = "  ·  ".join(x_ for x_ in (role, where) if x_)
    _tracked(d, (x + 28, y + 48), l2.upper(), mono(18), A(STEEL, a), 0.08)
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

# ---------------------------------------------------------------- title line (kicker + headline, bottom-left)
def title(t, dur, kicker, headline, fall=False):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 640, 1500, H), 110, 0.84 * k)); d = ImageDraw.Draw(im)
    c = acc(fall)
    _tracked(d, (122, 800), kicker.upper(), mono(20, "SemiBold"), A(c, 255 * k), 0.1)
    sz = 82
    while d.textlength(headline, font=syne(sz, 800)) > 1650 and sz > 44: sz -= 4
    a = k * ease((t - 0.2) / 0.6)
    d.text((118 + 14 * (1 - a), 836), headline, font=syne(sz, 800), fill=A(BONE, 255 * a))
    d.line((122, 836 + sz + 26, 122 + 160 * ease((t - 0.3) / 0.7), 836 + sz + 26), fill=A(c, 255 * k), width=3)
    return im

# ---------------------------------------------------------------- soundbite subtitles
def subs(t, dur, words, size=44, y=948):
    im = blank()
    if not words: return im
    f = ital(size + 4); d = ImageDraw.Draw(im); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 50 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    txt = " ".join(x[0] for x in g); tw = d.textlength(txt, font=f); x = (W - tw) / 2
    im.alpha_composite(_shade((int(x - 50), y - 14, int(x + tw + 50), y + size + 30), 24, 0.66)); d = ImageDraw.Draw(im)
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(BONE, 255 if t >= s - 0.05 else 120)); x += d.textlength(w_ + " ", font=f)
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); k = inout(t, dur, 0.3, 0.5)
    _tracked(d, (W - 44, H - 46), text.upper(), mono(13), A(BONE, 160 * k), 0.06, "r")
    return im

K.KINDS.update(chapter=chapter, number=number, quote=quote, iname=iname, name=name, date=date, title=title, subs=subs, source=source,
               docket=docket, splits=splits)
K.source = source
