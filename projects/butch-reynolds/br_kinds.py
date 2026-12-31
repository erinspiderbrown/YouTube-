"""Butch Reynolds identity "THE DOCKET" as animated overlay kinds (registers into modern.KINDS).
Court-filing motif: chapter cards are exhibit captions with real citations, numbers are typed onto an order sheet,
the lab's red pen ring draws itself, what was taken away gets one red strike. Type: Instrument Serif (display/quotes),
Courier Prime (typed filings, dates, sources), Bricolage Grotesque (small labels). Smooth eases, nothing slams."""
import sys, os, math
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import modern as K
from br_look import INK, PAPER, RED, TAG, DIM, WHITE, disp, ital, court, lab, specimen as _spec

W, H = 1920, 1080
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.5, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return tuple(c[:3]) + (int(max(0, min(255, a))),)
_C = {}
def _grad(kind, alpha, size):
    k = (kind, alpha, size)
    if k not in _C:
        im = blank(); d = ImageDraw.Draw(im, "RGBA")
        if kind == "bottom":
            for i in range(size): d.line([0, H - size + i, W, H - size + i], fill=INK + (int(alpha * (i / size) ** 1.3),))
        elif kind in ("left", "right"):
            for x in range(size + 300):
                a = alpha if x < size else int(alpha * (1 - (x - size) / 300) ** 1.5)
                xx = x if kind == "left" else W - 1 - x
                d.line([xx, 0, xx, H], fill=INK + (a,))
        elif kind == "top":
            for i in range(size): d.line([0, i, W, i], fill=INK + (int(alpha * (1 - i / size) ** 1.3),))
        _C[k] = im
    return _C[k]
def _wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) > maxw and cur: out.append(cur); cur = w_
        else: cur = s
    return out + [cur]
def rl(d, x, y, w, p, a=255, red=False):
    """thin filing rule drawing on left to right, a short red pen tick at its start"""
    ww = int(w * max(0, min(1, p)))
    if ww <= 0: return
    d.line([x, y, x + ww, y], fill=A(PAPER, a * 0.75), width=2)
    d.line([x, y + 1, x + min(ww, 70), y + 1], fill=A(RED, a), width=4 if red else 3)
def typed(s, p): return s[:int(round(len(s) * max(0, min(1, p))))]
def flag(d, xr, y, s, a, f=None):
    f = f or court(34, True); tw = f.getlength(s)
    d.rectangle([xr - tw - 22, y - 4, xr, y + 44], outline=A(RED, a), width=3); d.text((xr - tw - 11, y), s, font=f, fill=A(RED, a))

def chapter(t, dur, num, ttl, cite="", sub=""):
    im = blank(); k = inout(t, dur, 0.55, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), INK + (int(238 * k),))); d = ImageDraw.Draw(im, "RGBA")
    d.text((150, 330), f"EXHIBIT {int(num):02d}", font=court(30, True), fill=A(TAG, 255 * k * ease(t / 0.4)))
    f = disp(150); off = 26 * (1 - ease((t - 0.15) / 0.8))
    d.text((144, 380 + off), ttl, font=f, fill=A(WHITE, 255 * k * ease((t - 0.15) / 0.6)))
    rl(d, 150, 590, max(820, f.getlength(ttl)), ease((t - 0.35) / 1.0), 255 * k)
    if cite: d.text((150, 612), typed(cite, (t - 0.7) / 0.8), font=court(26), fill=A(DIM, 255 * k))
    if sub: d.text((150, 656), sub, font=court(26), fill=A(PAPER, 255 * k * ease((t - 1.2) / 0.5)))
    return im

def iname(t, dur, nm, role="", where=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad("bottom", int(205 * k), 400)); d = ImageDraw.Draw(im, "RGBA")
    x, y = 140, H - 380; f1 = disp(78); s = " · ".join(v for v in (role, where) if v)
    d.text((x, y + 18 * (1 - ease(t / 0.6))), nm, font=f1, fill=A(WHITE, 255 * k * ease(t / 0.5)))
    rl(d, x + 2, y + 100, f1.getlength(nm), ease((t - 0.2) / 0.8), 255 * k)
    if s: d.text((x + 2, y + 120), typed(s, (t - 0.5) / 0.7), font=court(26), fill=A(PAPER, 255 * k))
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    im = blank(); k = inout(t, dur, 0.45, 0.45)
    im.alpha_composite(_grad("top", int(160 * k), 260)); d = ImageDraw.Draw(im, "RGBA")
    d.text((110, 78), typed(text.upper(), (t - 0.1) / 0.6), font=court(36, True), fill=A(WHITE, 255 * k))
    rl(d, 112, 128, 360, ease((t - 0.2) / 0.7), 255 * k)
    if sub: d.text((112, 142), sub, font=court(24), fill=A(PAPER, 255 * k * ease((t - 0.6) / 0.5)))
    return im

def number(t, dur, value, label="", sub="", kicker="", struck=False):
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_grad("left", int(205 * k), 720)); d = ImageDraw.Draw(im, "RGBA")
    x, y0 = 150, 270; f = disp(210 if len(value) <= 8 else 150); p = ease(t / 0.9); shown = ""
    for i, c in enumerate(value):
        shown += str((int(t * 24) + i * 3) % 10) if (c.isdigit() and p < 1 and i >= int(p * len(value))) else c
    if kicker: d.text((x + 4, y0 - 36), kicker.upper(), font=court(28, True), fill=A(RED if kicker.isupper() else TAG, 255 * k))
    d.text((x, y0), shown, font=f, fill=A(WHITE, 255 * k))
    fw = f.getlength(value)
    if struck:
        q = ease((t - 1.3) / 0.5)
        if q > 0: d.line([(x - 10, y0 + 150), (x - 10 + (fw + 20) * q, y0 + 120)], fill=A(RED, 255 * k), width=10)
    rl(d, x + 6, y0 + 262, min(760, fw), ease((t - 0.4) / 0.8), 255 * k)
    if label: d.text((x + 6, y0 + 286), label, font=lab(40, 600), fill=A(WHITE, 240 * k * ease((t - 0.3) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, court(26), 700)):
            d.text((x + 6, y0 + 344 + j * 36), ln, font=court(26), fill=A(PAPER, 255 * k * ease((t - 0.5) / 0.5)))
    return im

def rows(t, dur, title, rws, side="right", foot=""):
    """typed order sheet: rows [(label, value)]; '!TEXT' -> red boxed TEXT; rows arrive one by one"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(side, int(228 * k), 780)); d = ImageDraw.Draw(im, "RGBA")
    w = 680; x = W - 160 - w if side == "right" else 160; n = len(rws); rowh = 68
    y = max(150, (H - (n * rowh + 110)) // 2)
    d.text((x, y), title.upper(), font=court(28, True), fill=A(TAG, 255 * k))
    rl(d, x, y + 46, w, ease(t / 0.7), 255 * k); y += 78
    step = max(0.35, min(0.8, (dur - 1.8) / max(1, n)))
    for i, (cp, v) in enumerate(rws):
        a = 255 * k * ease((t - 0.5 - i * step) / 0.35); yy = y + i * rowh
        if a <= 1: continue
        d.line([x, yy + rowh - 10, x + w, yy + rowh - 10], fill=A((70, 76, 86), a), width=1)
        d.text((x, yy + 6), cp, font=court(32), fill=A(PAPER, a))
        if v and v.startswith("!"): flag(d, x + w, yy + 4, v[1:], a)
        elif v: d.text((x + w, yy + 6), v, font=court(32, True), fill=A(WHITE, a), anchor="ra")
    if foot: d.text((x, y + n * rowh + 14), foot, font=court(24), fill=A(DIM, 255 * k * ease((t - 0.6 - n * step) / 0.5)))
    return im

def quote(t, dur, text, who=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    f = ital(66); lines = _wrap(text, f, 1400); lh = 80
    im.alpha_composite(_grad("bottom", int(235 * k), 300 + len(lines) * lh)); d = ImageDraw.Draw(im, "RGBA")
    y0 = H - 160 - len(lines) * lh; x = 200
    for j, ln in enumerate(lines):
        s = ("“" if j == 0 else "") + ln + ("”" if j == len(lines) - 1 else "")
        d.text((x, y0 + j * lh), s, font=f, fill=A(WHITE, 255 * k * ease((t - 0.15 - j * 0.14) / 0.5)))
    yy = y0 + len(lines) * lh + 24
    d.line([x + 2, yy, x + 2 + 80 * ease((t - 0.4) / 0.6), yy], fill=A(RED, 255 * k), width=4)
    if who: d.text((x + 2, yy + 16), who, font=court(24), fill=A(PAPER, 255 * k * ease((t - 0.5) / 0.5)))
    return im

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    f = disp(80); lines = _wrap(headline, f, 1480); lh = 92
    im.alpha_composite(_grad("bottom", int(230 * k), 440)); d = ImageDraw.Draw(im, "RGBA")
    x, y0 = 150, H - 170 - len(lines) * lh
    d.text((x + 2, y0 - 52), kicker.upper(), font=court(26, True), fill=A(TAG, 255 * k))
    for j, ln in enumerate(lines): d.text((x, y0 + j * lh), ln, font=f, fill=A(WHITE, 255 * k * ease((t - 0.2 - j * 0.12) / 0.5)))
    rl(d, x + 4, y0 + len(lines) * lh + 18, 420, ease((t - 0.4) / 0.8), 255 * k)
    return im

_SP = {}
def specimens(t, dur, hot="H6"):
    """two specimen tags (H5 = Butch's, H6 = the one circled positive); the red pen ring draws around `hot`"""
    im = blank(); k = inout(t, dur, 0.55, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), INK + (int(200 * k),))); d = ImageDraw.Draw(im, "RGBA")
    for i, (code, l2) in enumerate((("H5", "REYNOLDS, H. · MONTE CARLO"), ("H6", "circled · POSITIVE"))):
        if code not in _SP: _SP[code] = _spec(code, l2, 520, 250)
        tg = _SP[code]; p = ease((t - 0.2 - i * 0.35) / 0.7)
        tg2 = tg.rotate((-3 if i == 0 else 2.5) * (1 + (1 - p)), resample=Image.BICUBIC, expand=True)
        a = tg2.getchannel("A").point(lambda v: int(v * k * p)); tg2.putalpha(a)
        im.alpha_composite(tg2, (330 + i * 700, int(390 + 60 * (1 - p))))
    q = ease((t - 1.4) / 0.9)
    if q > 0:
        x0, y0, x1, y1 = (1000, 340, 1620, 720) if hot == "H6" else (300, 340, 920, 720)
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; pts = []
        for i in range(int(140 * q) + 2):
            th = -0.35 + i / 139 * (2 * math.pi + 0.55); j = 1 + 0.035 * math.sin(3 * th + 3)
            pts.append((cx + rx * j * math.cos(th), cy + ry * j * math.sin(th) - 6 * th / (2 * math.pi)))
        d.line(pts, fill=A(RED, 255 * k), width=8, joint="curve")
    d.text((330, 260), "LAB DOCUMENTS · TWO PAGES", font=court(28, True), fill=A(TAG, 255 * k * ease(t / 0.5)))
    return im

def ring(t, dur, x0, y0, x1, y1, text=""):
    im = blank(); k = inout(t, dur, 0.2, 0.45); d = ImageDraw.Draw(im, "RGBA")
    p = ease(t / 0.9); a = 255 * k
    if p > 0:
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; pts = []
        for i in range(int(140 * p) + 2):
            th = -0.35 + i / 139 * (2 * math.pi + 0.55); j = 1 + 0.035 * math.sin(3 * th + 5)
            pts.append((cx + rx * j * math.cos(th), cy + ry * j * math.sin(th)))
        d.line(pts, fill=A(RED, a), width=8, joint="curve")
    if text:
        f = court(30, True); tw = f.getlength(text); tx = x1 + 30 if x1 + 30 + tw < W - 60 else x0 - 30 - tw; ty = y0 + 20
        aa = 255 * k * ease((t - 0.8) / 0.4)
        d.rectangle([tx - 12, ty - 8, tx + tw + 12, ty + 42], fill=A(INK, aa * 0.85)); d.text((tx, ty), text, font=f, fill=A(WHITE, aa))
    return im

def strike(t, dur, x0, y, x1, text=""):
    """one red pen strike across something that got taken away"""
    im = blank(); k = inout(t, dur, 0.1, 0.45); d = ImageDraw.Draw(im, "RGBA"); q = ease((t - 0.2) / 0.5)
    if q > 0: d.line([(x0, y + 10), (x0 + (x1 - x0) * q, y + 10 - 22 * q)], fill=A(RED, 255 * k), width=12)
    if text and t > 0.8:
        f = court(34, True); d.text((x0, y + 50), typed(text, (t - 0.8) / 0.6), font=f, fill=A(RED, 255 * k))
    return im

def subs(t, dur, words, size=44, y=950):
    im = blank()
    if not words: return im
    f = lab(size, 560); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 56 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    txt = " ".join(x[0] for x in g); tw = f.getlength(txt); x = (W - tw) / 2
    im.alpha_composite(_grad("bottom", 190, 300)); d = ImageDraw.Draw(im, "RGBA")
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(WHITE, 255 if t >= s - 0.05 else 120)); x += f.getlength(w_ + " ")
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 48, H - 50), text, font=court(19), fill=A((215, 212, 205), 190 * k), anchor="ra")
    return im

K.KINDS.update(chapter=chapter, iname=iname, name=name, date=date, number=number, quote=quote, title=title,
               rows=rows, specimens=specimens, ring=ring, strike=strike, subs=subs, source=source)
K.source = source
