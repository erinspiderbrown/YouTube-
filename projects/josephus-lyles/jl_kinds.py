"""Josephus Lyles identity, "THE NEXT LANE OVER" (style frame, 12 Dec 2026).
Two neighbouring lanes: Noah's lit in sodium amber, Josephus's in slate shadow. Every label sits between two chalk lane lines.
Type: Fraunces SemiBold (display), Fraunces Italic (quotes), Archivo Narrow Medium (data, sentence case). Smooth eases only.
Import after modern: registers into modern.KINDS and replaces modern.source."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import modern as K
from jl_look import NIGHT, CHALK, AMBER, SLATE, DIM, disp as _disp, ital as _ital, lab as _lab

W, H = 1920, 1080
_fc = {}
def _c(fn, s):
    k = (fn.__name__, int(s))
    if k not in _fc: _fc[k] = fn(int(s))
    return _fc[k]
def disp(s): return _c(_disp, s)
def ital(s): return _c(_ital, s)
def lab(s): return _c(_lab, s)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.5, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return tuple(c) + (int(max(0, min(255, a))),)

_SH = {}
def _shade(box, blur, alpha):
    key = (box, blur)
    if key not in _SH:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); _SH[key] = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", (W, H), NIGHT + (0,)); im.putalpha(_SH[key].point(lambda v: int(v * alpha))); return im
_GR = {}
def _grad(h0, alpha):
    k = (h0, alpha)
    if k not in _GR:
        im = blank(); d = ImageDraw.Draw(im, "RGBA")
        for i in range(h0): d.line([0, H - h0 + i, W, H - h0 + i], fill=NIGHT + (int(alpha * (i / h0) ** 1.2),))
        _GR[k] = im
    return _GR[k].copy()
def _left(alpha, w=820):
    k = ("L", alpha, w)
    if k not in _GR:
        im = blank(); d = ImageDraw.Draw(im, "RGBA")
        for x in range(w + 300):
            a = alpha if x < w else int(alpha * (1 - (x - w) / 300) ** 1.5)
            d.line([x, 0, x, H], fill=NIGHT + (a,))
        _GR[k] = im
    return _GR[k].copy()
def _wrap(text, f, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) <= maxw or not cur: cur = s
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines
def _lanes(d, x, y, h, gap, a, g=1.0, col=CHALK, lw=3):
    """two lane lines drawn upward from the ground as g goes 0->1"""
    hh = h * g
    d.line([x, y + h, x, y + h - hh], fill=A(col, a), width=lw); d.line([x + gap, y + h, x + gap, y + h - hh], fill=A(col, a), width=lw)

def chapter(t, dur, num, l1, l2="", sub="", lit=0):
    """full-frame card: two lanes running into the dark (Noah's lit, Josephus's shadowed), Part N, Fraunces title"""
    im = blank(); k = inout(t, dur, 0.6, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), NIGHT + (int(225 * k),)))
    d = ImageDraw.Draw(im, "RGBA"); g = ease((t - 0.1) / 1.0)
    vx, vy = W * 0.5, H * 0.42; xs = [W * 0.20, W * 0.50, W * 0.80]
    if g > 0.02:
        gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl, "RGBA")
        yb = vy + (H - vy) * g
        def pt(x0, yy): return (vx + (x0 - vx) * (yy - vy) / (H - vy), yy)
        gd.polygon([pt(xs[0], H), pt(xs[1], H), (vx, vy)], fill=(232, 163, 61, int(70 * k)))
        gd.polygon([pt(xs[1], H), pt(xs[2], H), (vx, vy)], fill=(122, 142, 170, int(26 * k)))
        gl = gl.filter(ImageFilter.GaussianBlur(18)); im.alpha_composite(gl); d = ImageDraw.Draw(im, "RGBA")
        for x0 in xs:
            x1, y1 = pt(x0, H); x2, y2 = vx + (x1 - vx) * (1 - g) * 0 + (x1 - vx) * 0, vy
            d.line([x1, y1, x1 + (vx - x1) * g, y1 + (vy - y1) * g], fill=A(CHALK, 150 * k), width=3)
    ty = 150; dy = int(26 * (1 - ease(t / 0.9)))
    d.text((W / 2, ty + dy), f"Part {num}", font=lab(34), fill=A(AMBER, 255 * k), anchor="mm")
    d.text((W / 2, ty + 92 + dy), l1 if not l2 else l1 + " " + l2, font=disp(92), fill=A(CHALK, 255 * ease((t - 0.15) / 0.6) * k), anchor="mm")
    if sub: d.text((W / 2, ty + 180 + dy), sub, font=ital(42), fill=A(DIM, 255 * ease((t - 0.4) / 0.6) * k), anchor="mm")
    return im

def number(t, dur, value, label="", sub="", kicker=""):
    """stat on the left between two lane lines: kicker (amber), big Fraunces number (digits roll in), label, sub"""
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_left(int(175 * k), 700)); d = ImageDraw.Draw(im, "RGBA")
    f = disp(200 if len(value) <= 6 else 150); p = ease(t / 0.9); shown = ""
    for i, c in enumerate(value):
        shown += str((int(t * 30) + i * 3) % 10) if (c.isdigit() and p < 1 and i >= int(p * len(value))) else c
    tw = max(f.getlength(value), 420) + 90
    _lanes(d, 100, 170, 560, tw, 200 * k, ease(t / 0.7))
    if kicker: d.text((140, 200), kicker, font=lab(32), fill=A(AMBER, 255 * k))
    d.text((134, 240), shown, font=f, fill=A(CHALK, 255 * k))
    if label: d.text((140, 500), label, font=lab(36), fill=A(CHALK, 240 * ease((t - 0.3) / 0.5) * k))
    if sub:
        for j, ln in enumerate(_wrap(sub, lab(30), tw - 70)): d.text((140, 552 + j * 40), ln, font=lab(30), fill=A((175, 195, 225), 255 * ease((t - 0.5) / 0.5) * k))
    return im

def compare(t, dur, rows, head="Same age, next lane over"):
    """Noah (lit lane) vs Josephus (shadow lane), one row per year, rows arrive one at a time"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), NIGHT + (int(238 * k),))); d = ImageDraw.Draw(im, "RGBA")
    cx = W / 2; lw = 610; top = 270; rh = 120; gp = 80; n = len(rows); bot = top + rh * n
    g = ease((t - 0.1) / 0.8)
    d.rectangle([cx - lw - gp, top - 100, cx - gp, bot], fill=(232, 163, 61, int(38 * k * g)))
    d.rectangle([cx + gp, top - 100, cx + lw + gp, bot], fill=(122, 142, 170, int(28 * k * g)))
    for x in (cx - lw - gp, cx - gp, cx + gp, cx + lw + gp):
        d.line([x, bot, x, bot - (bot - top + 100) * g], fill=A(CHALK, 170 * k), width=3)
    d.text((cx, 140), head, font=ital(58), fill=A(CHALK, 255 * k), anchor="mm")
    d.text((cx - gp - lw / 2, top - 52), "Noah", font=disp(52), fill=A(AMBER, 255 * k * g), anchor="mm")
    d.text((cx + gp + lw / 2, top - 52), "Josephus", font=disp(52), fill=A(SLATE, 255 * k * g), anchor="mm")
    step = max(0.45, (dur - 2.2) / max(1, n))
    for i, (yr, a, b) in enumerate(rows):
        ra = 255 * ease((t - 0.8 - i * step) / 0.5) * k; y = top + 20 + i * rh + 40
        d.text((cx, y), yr, font=lab(32), fill=A(DIM, ra), anchor="mm")
        d.text((cx - gp - 30, y), a, font=lab(40), fill=A(CHALK, ra), anchor="rm")
        d.text((cx + gp + 30, y), b, font=lab(40), fill=A((205, 210, 220), ra), anchor="lm")
    return im

def date(t, dur, text, sub=""):
    """top-left data tag between lane lines"""
    im = blank(); k = inout(t, dur, 0.45, 0.45); d0 = ImageDraw.Draw(im, "RGBA")
    f1, f2 = disp(52), lab(28); tw = max(f1.getlength(text), f2.getlength(sub) if sub else 0) + 64
    im.alpha_composite(_shade((60, 40, int(140 + tw), 230), 40, 0.55 * k)); d = ImageDraw.Draw(im, "RGBA")
    _lanes(d, 90, 62, 150, tw, 210 * k, ease(t / 0.6), lw=2)
    d.text((122, 76), text, font=f1, fill=A(CHALK, 255 * k))
    if sub: d.text((124, 156), sub, font=f2, fill=A(AMBER, 255 * ease((t - 0.2) / 0.5) * k))
    return im

def label(t, dur, value, l1, l2="", px=1100, py=560): return number(t, dur, value, l1, l2)

def quote(t, dur, text, who="", hot=""):
    """Fraunces italic quote, amber lane line on the left, soft bottom gradient"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(600, int(235 * k))); d = ImageDraw.Draw(im, "RGBA")
    f = ital(62); lines = _wrap("“" + text + "”", f, 1500); y = H - 140 - len(lines) * 76
    _lanes(d, 130, y - 70, len(lines) * 76 + 110, 0, 255 * k, ease(t / 0.6), AMBER, 4)
    if who: d.text((170, y - 62), who, font=lab(30), fill=A(AMBER, 255 * k))
    for j, ln in enumerate(lines):
        d.text((168, y + j * 76), ln, font=f, fill=A(CHALK, 255 * ease((t - 0.15 - j * 0.12) / 0.5) * k))
    return im

def iname(t, dur, nm, role="", where=""):
    """name between two lane lines, lower left"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(380, int(185 * k))); d = ImageDraw.Draw(im, "RGBA")
    f1, f2 = disp(56), lab(30); s = " · ".join(x for x in (role, where) if x)
    tw = max(f1.getlength(nm), f2.getlength(s)) + 100; x, y = 110, H - 270
    col = AMBER if nm.startswith("Noah") or nm.startswith("Kevin") else (175, 195, 225)
    _lanes(d, x, y, 170, tw, 220 * k, ease(t / 0.6))
    d.text((x + 35, y + 22), nm, font=f1, fill=A(CHALK, 255 * k))
    if s: d.text((x + 37, y + 104), s, font=f2, fill=A(col, 255 * ease((t - 0.2) / 0.5) * k))
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(440, int(225 * k))); d = ImageDraw.Draw(im, "RGBA")
    d.text((164, H - 270), kicker, font=lab(32), fill=A(AMBER, 255 * k))
    for j, ln in enumerate(_wrap(headline, disp(70), 1500)):
        d.text((160, H - 222 + j * 82), ln, font=disp(70), fill=A(CHALK, 255 * ease((t - 0.2) / 0.5) * k))
    return im

def board(t, dur, rows, head=""):
    """results list [(place, name, mark, hi)] on the right, between lane lines; hi=1 amber (Noah), 2 slate-bright (Josephus)"""
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_shade((1020, 190, 1880, 330 + 76 * len(rows)), 50, 0.78 * k)); d = ImageDraw.Draw(im, "RGBA")
    _lanes(d, 1060, 200, 110 + 76 * len(rows), 780, 190 * k, ease(t / 0.6), lw=2)
    if head: d.text((1096, 220), head, font=lab(32), fill=A(AMBER, 255 * k))
    for i, (pl, nm, mk, hi) in enumerate(rows):
        a = 255 * ease((t - 0.2 - i * 0.15) / 0.5) * k; y = 286 + i * 76
        col = AMBER if hi == 1 else ((175, 195, 225) if hi == 2 else CHALK)
        d.text((1096, y), pl, font=lab(38), fill=A(DIM, a)); d.text((1160, y), nm, font=lab(38), fill=A(col, a))
        d.text((1810, y), mk, font=lab(38), fill=A(col, a), anchor="ra")
    return im

def subs(t, dur, words, size=44, y=950):
    im = blank()
    if not words: return im
    f = lab(size + 4); d = ImageDraw.Draw(im, "RGBA"); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 56 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    txt = " ".join(x[0] for x in g); tw = f.getlength(txt); x = (W - tw) / 2
    im.alpha_composite(_shade((int(x - 50), y - 14, int(x + tw + 50), y + size + 30), 26, 0.62)); d = ImageDraw.Draw(im, "RGBA")
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(CHALK, 255 if t >= s - 0.05 else 125)); x += f.getlength(w_ + " ")
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 44, H - 54), text, font=lab(22), fill=A((215, 215, 215), 200 * k), anchor="ra")
    return im

K.KINDS.update(chapter=chapter, number=number, compare=compare, date=date, label=label, quote=quote, iname=iname, name=name,
               title=title, board=board, subs=subs, source=source)
K.source = source
