"""Sasha Zhoya identity, "TEN BARRIERS" (approved style frame, 11 Dec 2026).
A 110m race has 10 hurdles; the story has 10 barriers. Thin chalk gates, a 10-gate rail on chapter cards (one gate lit per chapter),
a junior-vs-senior hurdle drawing, motion-style leader-line labels. Palette ink navy / chalk / mint. Type: Syne (lowercase display),
Martian Mono (data), Instrument Serif italic (quotes). Smooth eases only, no pills, no glass boxes.
Import after modern: registers into modern.KINDS and replaces modern.source."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import modern as K
from sz_look import INK, CHALK, MINT, DIM, syne as _syne, mono as _mono, serif as _serif, gate

W, H = 1920, 1080
_fc = {}
def _c(fn, *a):
    k = (fn.__name__,) + a
    if k not in _fc: _fc[k] = fn(*a)
    return _fc[k]
def syne(s, w=800): return _c(_syne, int(s), w)
def mono(s, w=500): return _c(_mono, int(s), w)
def serif(s): return _c(_serif, int(s))
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.5, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return c + (int(max(0, min(255, a))),)

_SH = {}
def _shade(box, blur, alpha):
    key = (box, blur)
    if key not in _SH:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); _SH[key] = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", (W, H), INK + (0,)); im.putalpha(_SH[key].point(lambda v: int(v * alpha))); return im
_GR = {}
def _grad(h0, alpha, top=False):
    k = (h0, alpha, top)
    if k not in _GR:
        im = blank(); d = ImageDraw.Draw(im)
        for i in range(h0):
            a = int(alpha * (i / h0) ** 1.2); y = (h0 - 1 - i) if top else (H - h0 + i)
            d.line([0, y, W, y], fill=INK + (a,))
        _GR[k] = im
    return _GR[k].copy()
def _left(alpha, w=820):
    k = ("L", alpha, w)
    if k not in _GR:
        im = blank(); d = ImageDraw.Draw(im)
        for x in range(w + 260):
            a = alpha if x < w else int(alpha * (1 - (x - w) / 260) ** 1.5)
            d.line([x, 0, x, H], fill=INK + (a,))
        _GR[k] = im
    return _GR[k].copy()

def _track(d, xy, text, f, fill, sp=0.12, anchor="l"):
    x, y = xy; tw = sum(f.getlength(c) + f.size * sp for c in text) - f.size * sp
    if anchor == "r": x -= tw
    elif anchor == "c": x -= tw / 2
    for c in text: d.text((x, y), c, font=f, fill=fill); x += f.getlength(c) + f.size * sp
    return tw
def _wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) <= maxw or not cur: cur = s
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def _rail(d, lit, k):
    gw, gh, sp = 34, 22, 22; tot = 10 * gw + 9 * sp; x0 = (W - tot) // 2; y = H - 80
    for i in range(10):
        x = x0 + i * (gw + sp); a = 255 * ease(k * 1.6 - i * 0.06)
        if i == lit: gate(d, x, y, gw, gh, A(MINT, a), 3, fill=A(MINT, a))
        elif i < lit: gate(d, x, y, gw, gh, A(CHALK, a), 2)
        else: gate(d, x, y, gw, gh, A((95, 105, 125), a), 2)

def chapter(t, dur, num, l1, l2="", sub="", lit=0):
    """full-frame card over the (dimmed) shot: number, two-line lowercase title, mono sub, 10-gate rail"""
    im = blank(); k = inout(t, dur, 0.6, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), INK + (int(200 * k),)))
    d = ImageDraw.Draw(im); y0 = 330; dx = int(40 * (1 - ease(t / 0.9)))
    d.text((160 + dx, y0), num, font=mono(40), fill=A(MINT, 255 * k))
    d.text((160 + dx, y0 + 60), l1, font=syne(96, 700), fill=A(CHALK, 255 * ease((t - 0.1) / 0.6) * k))
    if l2: d.text((160 + dx, y0 + 170), l2, font=syne(96, 800), fill=A(CHALK, 255 * ease((t - 0.25) / 0.6) * k))
    if sub: _track(d, (164, y0 + (360 if l2 else 250)), sub.upper(), mono(24), A(DIM, 255 * ease((t - 0.5) / 0.6) * k), 0.04)
    _rail(d, lit, k * min(1, t / 1.0)); return im

def number(t, dur, value, label="", sub="", kicker=""):
    """stat panel on the left: kicker, big Syne number (digits roll in), label and sub"""
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_left(int(190 * k), 760)); d = ImageDraw.Draw(im)
    if kicker: _track(d, (110, 200), kicker.upper(), mono(24), A(MINT, 255 * k), 0.04)
    p = ease(t / 0.9); shown = ""
    for i, c in enumerate(value):
        if c.isdigit() and p < 1 and i >= int(p * len(value)): shown += str((int(t * 30) + i * 3) % 10)
        else: shown += c
    f = syne(220 if len(value) <= 6 else 160, 800)
    d.text((100, 230), shown, font=f, fill=A(CHALK, 255 * k))
    if label: d.text((112, 500), label, font=mono(28), fill=A(CHALK, 230 * ease((t - 0.3) / 0.5) * k))
    if sub:
        for j, ln in enumerate(_wrap(d, sub, mono(22, 400), 600)): d.text((112, 548 + j * 34), ln, font=mono(22, 400), fill=A(DIM, 255 * ease((t - 0.5) / 0.5) * k))
    return im

def heights(t, dur):
    """junior 99.0 cm vs senior 106.7 cm gates, drawn growing from the ground"""
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_left(int(200 * k), 800)); d = ImageDraw.Draw(im)
    _track(d, (110, 170), "110M HURDLES · SAME 10 BARRIERS", mono(24), A(MINT, 255 * k), 0.04)
    bx, by = 140, 800
    for i, (hcm, lab, col) in enumerate([(99.0, "JUNIOR  99.0 CM", MINT), (106.7, "SENIOR  106.7 CM", CHALK)]):
        g = ease((t - 0.3 - i * 0.5) / 0.8); x = bx + i * 330; hh = int(hcm * 3.6 * g)
        if hh > 6:
            gate(d, x, by - hh, int(hcm * 2.6), hh, A(col, 255 * k), 5)
            xx = x + int(hcm * 2.6) + 22; d.line([xx, by, xx, by - hh], fill=A(col, 200 * k), width=1); d.line([xx - 9, by - hh, xx + 9, by - hh], fill=A(col, 200 * k), width=1)
        d.text((x, by + 26), lab, font=mono(24), fill=A(col, 255 * g * k))
    d.line([110, by, 800, by], fill=A((90, 100, 120), 255 * k), width=2)
    d.text((112, by + 84), "+7.7 cm higher, about 3 inches.", font=mono(24, 400), fill=A(DIM, 255 * ease((t - 1.4) / 0.6) * k))
    return im

def date(t, dur, text, sub=""):
    """top-left date stamp with a small mint gate"""
    im = blank(); k = inout(t, dur, 0.45, 0.45)
    im.alpha_composite(_shade((60, 50, 900, 190), 40, 0.55 * k)); d = ImageDraw.Draw(im); dx = int(24 * (1 - ease(t / 0.6)))
    gate(d, 100 + dx, 86, 30, 20, A(MINT, 255 * k), 3, fill=A(MINT, 255 * k))
    d.text((150 + dx, 70), text, font=syne(50, 700), fill=A(CHALK, 255 * k))
    if sub: _track(d, (152 + dx, 134), sub.upper(), mono(20), A(DIM, 255 * k), 0.04)
    return im

def label(t, dur, value, l1, l2="", px=1100, py=560):
    """leader-line label pointing at the athlete (style frame D)"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); d = ImageDraw.Draw(im); g = ease(t / 0.7)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], outline=A(MINT, 255 * k), width=3)
    x1, y1 = px + 190 * g, py - 190 * g; d.line([px + 8, py - 8, x1, y1], fill=A(MINT, 255 * k), width=2)
    if g > 0.98: d.line([x1, y1, x1 + 330 * ease((t - 0.6) / 0.5), y1], fill=A(MINT, 255 * k), width=2)
    a2 = 255 * ease((t - 0.7) / 0.5) * k
    d.text((px + 200, py - 300), value, font=syne(96, 800), fill=A(CHALK, a2))
    d.text((px + 202, py - 176), l1.upper(), font=mono(20), fill=A(CHALK, a2))
    if l2: d.text((px + 202, py - 148), l2, font=mono(18, 400), fill=A(MINT, a2))
    return im

def quote(t, dur, text, who="", hot=""):
    """serif quote, lower third over a soft bottom gradient (audio-only soundbites and on-screen quotes)"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(560, int(235 * k))); d = ImageDraw.Draw(im)
    f = serif(60); lines = _wrap(d, "“" + text + "”", f, 1560); y = H - 150 - len(lines) * 70
    gate(d, 122, y - 72, 26, 17, A(MINT, 255 * k), 2, fill=A(MINT, 255 * k))
    if who: _track(d, (164, y - 76), who.upper(), mono(20), A(DIM, 255 * k), 0.04)
    for j, ln in enumerate(lines):
        a = 255 * ease((t - 0.15 - j * 0.12) / 0.5) * k
        d.text((160, y + j * 70), ln, font=f, fill=A(MINT if hot and hot in ln else CHALK, a))
    return im

def iname(t, dur, nm, role="", where=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(360, int(200 * k))); d = ImageDraw.Draw(im); dx = int(30 * (1 - ease(t / 0.6)))
    gate(d, 120 + dx, H - 262, 26, 17, A(MINT, 255 * k), 2, fill=A(MINT, 255 * k))
    d.text((162 + dx, H - 274), nm.lower(), font=syne(46, 700), fill=A(CHALK, 255 * k))
    s = " · ".join(x for x in (role, where) if x)
    if s: _track(d, (164 + dx, H - 212), s.upper(), mono(20), A(DIM, 255 * ease((t - 0.2) / 0.5) * k), 0.04)
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(420, int(220 * k))); d = ImageDraw.Draw(im)
    _track(d, (164, H - 250), kicker.upper(), mono(22), A(MINT, 255 * k), 0.04)
    for j, ln in enumerate(_wrap(d, headline, syne(64, 700), 1500)):
        d.text((160, H - 210 + j * 76), ln, font=syne(64, 700), fill=A(CHALK, 255 * ease((t - 0.2) / 0.5) * k))
    return im

def board(t, dur, rows, head=""):
    """results list: [(place, name, mark, hi)] in mono, right side"""
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_shade((1040, 220, 1860, 300 + 70 * len(rows)), 50, 0.75 * k)); d = ImageDraw.Draw(im)
    if head: _track(d, (1100, 240), head.upper(), mono(22), A(MINT, 255 * k), 0.04)
    for i, (pl, nm, mk, hi) in enumerate(rows):
        a = 255 * ease((t - 0.2 - i * 0.15) / 0.5) * k; y = 300 + i * 66; col = MINT if hi else CHALK
        d.text((1100, y), pl, font=mono(30), fill=A(DIM, a)); d.text((1170, y), nm, font=mono(30), fill=A(col, a))
        d.text((1800, y), mk, font=mono(30, 700), fill=A(col, a), anchor="ra")
    return im

def subs(t, dur, words, size=44, y=948):
    im = blank()
    if not words: return im
    f = serif(size + 8); d = ImageDraw.Draw(im); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 52 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    txt = " ".join(x[0] for x in g); tw = f.getlength(txt); x = (W - tw) / 2
    im.alpha_composite(_shade((int(x - 50), y - 14, int(x + tw + 50), y + size + 30), 26, 0.62)); d = ImageDraw.Draw(im)
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(CHALK, 255 if t >= s - 0.05 else 125)); x += f.getlength(w_ + " ")
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 44, H - 52), text, font=mono(15, 300), fill=A((215, 215, 215), 200 * k), anchor="ra")
    return im

K.KINDS.update(chapter=chapter, number=number, heights=heights, date=date, label=label, quote=quote, iname=iname, name=name,
               title=title, board=board, subs=subs, source=source)
K.source = source
