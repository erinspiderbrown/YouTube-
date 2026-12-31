"""Quincy Hall identity "THE DRIFT" (see qh_look.py). Re-skinned from the Hunter kinds; Built from the Asafa kinds as animated overlay kinds (registers into modern.KINDS).
TICKER: Martian Mono quotes with green down-deltas, scrolling ticker rails, a live index line.
LEDGER: the same grid as a sanctions ledger in alarm red. Instrument Serif headlines and quotes. Smooth eases only."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
from qh_look import M, I, GREEN, RED, SODIUM, STEEL, CREAM, GRAPH, MUTE, LIME, CORAL, GOLD, RUST

W, H = 1920, 1080
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.5, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return tuple(c[:3]) + (int(max(0, min(255, a))),)
_C = {}
def scrim(kind, alpha):
    if kind not in _C:
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        if kind == "bottom": m = np.clip((y - 0.40) / 0.60, 0, 1) ** 1.6 + 0 * x
        elif kind == "left": m = np.clip((0.82 - x) / 0.82, 0, 1) ** 1.2 + 0 * y
        elif kind == "top": m = np.clip((0.42 - y) / 0.42, 0, 1) ** 1.6 + 0 * x
        else: m = 0.70 + 0.30 * np.clip(((x - .5) ** 2 + (y - .5) ** 2) / 0.5, 0, 1) + 0 * x * y
        _C[kind] = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    im = Image.new("RGBA", (W, H), GRAPH + (0,)); im.putalpha(_C[kind].point(lambda v: int(v * alpha / 255))); return im
def _wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) > maxw and cur: out.append(cur); cur = w_
        else: cur = s
    return out + [cur]
def shadow(layer, radius=12, alpha=140, dy=3):
    a = layer.getchannel("A").filter(ImageFilter.GaussianBlur(radius)).point(lambda v: int(v * alpha / 255))
    sh = Image.new("RGBA", layer.size, GRAPH + (0,)); sh.putalpha(a)
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(layer); return out
def finish(base, layer): base.alpha_composite(shadow(layer)); return base
def hair(d, x, y, w, p, a, col=GREEN, width=2):
    lw = int(w * ease(p))
    if lw > 0: d.line([x, y, x + lw, y], fill=A(col, a), width=width)
def tri(d, x, y, s, a, col=GREEN, down=True):
    if down: d.polygon([(x, y), (x + s, y), (x + s / 2, y + s * 0.8)], fill=A(col, a))
    else: d.polygon([(x, y + s * 0.8), (x + s, y + s * 0.8), (x + s / 2, y)], fill=A(col, a))
def roll(ch, p):
    return str((int(ch) + int((1 - p) * 9)) % 10) if ch.isdigit() and p < 1 else ch

TAPE = ["2016  46.82 Raytown South", "2019  NCAA 400m hurdles title", "2023  worlds bronze 44.37", "2024  trials win 44.17",
        "2024  Olympic gold 43.40", "2025  pulled out of Grand Slam Track", "2025  last race June 6", "2026  45.54 in 8th",
        "2026  46.47, no final"]
def rail(d, t, y, a, speed=90, col=MUTE, size=22):
    """scrolling ticker tape with times"""
    f = M(size, 400); txt = "     ".join(TAPE) + "     "; Lw = f.getlength(txt)
    x = -((t * speed) % Lw)
    while x < W:
        cx = x
        for seg in [txt]:
            d.text((cx, y), seg, font=f, fill=A(col, a)); cx += f.getlength(seg)
            if cx < x + Lw - 5: tri(d, cx + 4, y + 6, size * 0.6, a, GREEN); cx += f.getlength("\u25bc")
        x += Lw
    d.line((0, y - 12, W, y - 12), fill=A(CREAM, a * 0.25), width=1)
    d.line((0, y + size + 14, W, y + size + 14), fill=A(CREAM, a * 0.25), width=1)

# ------------------------------------------------------------------ basic kinds
def iname(t, dur, nm, role="", where=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 210 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, H - 250; dx = 14 * (1 - ease(t / 0.7))
    hair(d, x, y - 14, 70, t / 0.6, 235 * k)
    d.text((x + dx, y), nm, font=I(104), fill=A(CREAM, 255 * k * ease(t / 0.5)))
    sub = "  /  ".join(v for v in (role, where) if v)
    if sub: d.text((x + dx * 1.5, y + 122), sub, font=M(24, 400), fill=A(MUTE, 240 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("top", 200 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 84
    n = int(len(text) * ease(t / 0.7))
    d.text((x, y), text[:n], font=M(28, 500), fill=A(GREEN, 245 * k))
    if sub: d.text((x, y + 52 + 8 * (1 - ease((t - 0.25) / 0.5))), sub, font=I(76), fill=A(CREAM, 255 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)

def number(t, dur, value, label="", sub="", delta="", tone="sodium"):
    """a quote: big mono figure rolls in digit by digit, a down-arrow delta ticks in beside it"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 236 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 118, 210
    col = RED if tone in ("red", "steel") else GREEN
    f = M(200 if len(value) <= 5 else 160 if len(value) <= 8 else 120, 650, 75)
    xx = x
    for i, ch in enumerate(value):
        p = ease((t - 0.05 - i * 0.06) / 0.45)
        d.text((xx, y0 + 22 * (1 - p)), roll(ch, p), font=f, fill=A(CREAM, 255 * k * min(1, p * 1.6)))
        xx += f.getlength(ch)
    bb = d.textbbox((x, y0), value, font=f)
    if delta:
        q = ease((t - 0.5) / 0.4); fd = M(46, 600)
        tri(d, bb[2] + 44, bb[1] + 30, 34, 255 * k * q, col, down=not delta.startswith("+"))
        d.text((bb[2] + 92, bb[1] + 14), delta.lstrip("+"), font=fd, fill=A(col, 255 * k * q))
    hair(d, bb[0], bb[3] + 30, bb[2] - bb[0], (t - 0.35) / 0.7, 230 * k, col=col, width=2)
    yb = bb[3] + 54
    if label: d.text((x + 2, yb), label, font=I(70), fill=A(CREAM, 255 * k * ease((t - 0.4) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, M(24, 400), 900)):
            d.text((x + 4, yb + 96 + j * 38), ln, font=M(24, 400), fill=A(MUTE, 235 * k * ease((t - 0.6) / 0.5)))
    return finish(im, L)

def quote(t, dur, text, who="", mark=None):
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 236 * k))
    L = blank(); d = ImageDraw.Draw(L); f = I(96, True); lines = _wrap(text, f, 1340); lh = 108
    x = 250; y0 = (H - len(lines) * lh) // 2 - 30
    hair(d, x, y0 - 40, 80, t / 0.5, 235 * k)
    for j, ln in enumerate(lines):
        q = ease((t - 0.1 - j * 0.14) / 0.6); yy = y0 + j * lh + 16 * (1 - q)
        if mark and mark.lower() in ln.lower():
            i = ln.lower().index(mark.lower()); xs = x + f.getlength(ln[:i]); xe = xs + f.getlength(ln[i:i + len(mark)])
            hair(d, xs, yy + 92, xe - xs, (t - 0.8) / 0.7, 240 * k, width=3)
        d.text((x, yy), ln, font=f, fill=A(CREAM, 255 * k * q))
    if who: d.text((x, y0 + len(lines) * lh + 40), who, font=M(24, 400), fill=A(MUTE, 240 * k * ease((t - 0.5) / 0.5)))
    return finish(im, L)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 220 * k))
    L = blank(); d = ImageDraw.Draw(L); f = I(112); lines = _wrap(headline, f, 1560); lh = 112
    x, y0 = 120, H - 150 - len(lines) * lh
    if kicker: d.text((x + 2, y0 - 46), kicker, font=M(24, 500), fill=A(GREEN, 240 * k * ease(t / 0.5)))
    for j, ln in enumerate(lines):
        q = ease((t - 0.15 - j * 0.12) / 0.55); d.text((x, y0 + j * lh + 12 * (1 - q)), ln, font=f, fill=A(CREAM, 255 * k * q))
    return finish(im, L)

def chapter(t, dur, num, ttl):
    """chapter card: ticker rails scroll top and bottom, part label, big serif title"""
    im = blank(); k = inout(t, dur, 0.45, 0.6); im.alpha_composite(scrim("full", 250 * k))
    L = blank(); d = ImageDraw.Draw(L)
    rail(d, t + num * 7, 150, 200 * k); rail(d, t * 1.3 + num * 3, H - 180, 140 * k, speed=-70)
    d.text((300, 400), f"Part {int(num)}", font=M(28, 500), fill=A(GREEN, 255 * k * ease((t - 0.15) / 0.5)))
    hair(d, 300, 446, 160, t / 0.6, 230 * k)
    q = ease((t - 0.25) / 0.6); fc = I(132 if len(ttl) < 16 else 112)
    for j, ln in enumerate(_wrap(ttl, fc, W - 600)):
        d.text((294 + 24 * (1 - q), 460 + j * int(fc.size * 1.08)), ln, font=fc, fill=A(CREAM, 255 * k * q))
    return finish(im, L)

def subs(t, dur, words, size=40, y=966):
    im = blank()
    if not words: return im
    f = M(size - 6, 500); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 46 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    im.alpha_composite(scrim("bottom", 130)); L = blank(); d = ImageDraw.Draw(L)
    txt = " ".join(x[0] for x in g); x = (W - f.getlength(txt)) / 2
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(CREAM, 255 if t >= s - 0.05 else 120)); x += f.getlength(w_ + " ")
    return finish(im, L)

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 44, H - 46), text, font=M(16, 400), fill=A(CREAM, 165 * k), anchor="ra")
    return im
def rec(t, dur, *a): return blank()

# ------------------------------------------------------------------ identity kinds
def chart(t, dur, header, pts, big="", sub="", up=True, labels=()):
    """the index: a line draws across the years, the last point pulses; `labels` = indexes of points to annotate"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 242 * k))
    L = blank(); d = ImageDraw.Draw(L); x0, x1, y0, y1 = 200, W - 200, 430, 900
    xs = [p[0] for p in pts]; vs = [p[1] for p in pts]; lo, hi = min(vs), max(vs); pad = (hi - lo) * 0.12 or 1
    X = lambda v: x0 + (x1 - x0) * (v - xs[0]) / (xs[-1] - xs[0])
    Y = lambda v: y1 - (y1 - y0) * (v - lo + pad) / (hi - lo + 2 * pad)
    d.text((x0, 140), header, font=M(26, 400), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    q = ease((t - 0.2) / 0.6)
    if big: d.text((x0 - 6, 176 + 12 * (1 - q)), big, font=I(150), fill=A(CREAM, 255 * k * q))
    if sub: d.text((x0 + (I(150).getlength(big) + 40 if big else 0), 250), sub, font=M(26, 500), fill=A(GREEN, 240 * k * ease((t - 0.5) / 0.5)))
    for gy in range(4):
        yy = y0 + (y1 - y0) * gy / 3; d.line((x0, yy, x1, yy), fill=A(CREAM, 30 * k), width=1)
    shown = []
    for i, v in enumerate(xs):
        if i in (0, len(xs) - 1) or i in labels or all(abs(X(v) - X(u)) > 90 for u in shown):
            if all(abs(X(v) - X(u)) > 70 for u in shown):
                shown.append(v); d.text((X(v), y1 + 22), str(v), font=M(18, 400), fill=A(MUTE, 220 * k), anchor="ma")
    p = ease((t - 0.4) / 2.0); n = len(pts); upto = p * (n - 1)
    line = []
    for i in range(n):
        if i <= upto: line.append((X(xs[i]), Y(vs[i])))
        elif i - 1 < upto:
            f_ = upto - (i - 1); a0 = (X(xs[i - 1]), Y(vs[i - 1])); a1 = (X(xs[i]), Y(vs[i]))
            line.append((a0[0] + (a1[0] - a0[0]) * f_, a0[1] + (a1[1] - a0[1]) * f_))
    if len(line) > 1: d.line(line, fill=A(GREEN, 255 * k), width=4, joint="curve")
    for i in range(n):
        if i <= upto:
            cx, cy = X(xs[i]), Y(vs[i]); r = 5
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=A(GREEN, 255 * k))
            if i in labels: d.text((cx, cy - 46), str(vs[i]), font=M(26, 600), fill=A(CREAM, 250 * k), anchor="ma")
    if line and p >= 1:
        cx, cy = line[-1]; r = 10 + 6 * abs(np.sin(t * 3))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=A(GREEN, 200 * k), width=2)
    return finish(im, L)

def bars(t, dur, header, rows, foot=""):
    """counts: horizontal bars grow (label, value), the last bar in green"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 244 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0, rh = 140, 300, 170; mx = max(v for _, v in rows)
    d.text((x, 190), header, font=M(26, 400), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    for i, (lab, v) in enumerate(rows):
        st = 0.3 + i * 0.5; q = ease((t - st) / 0.9); y = y0 + i * rh; last = i == len(rows) - 1
        col = GREEN if last else CREAM
        d.text((x, y), lab, font=M(26, 500), fill=A(MUTE, 240 * k * min(1, q * 2)))
        w = 1100 * v / mx * q
        d.rectangle((x, y + 46, x + w, y + 46 + 22), fill=A(col, (235 if last else 120) * k))
        d.text((x + w + 26, y + 18), f"{int(round(v * q)):,}", font=M(64, 600), fill=A(col, 255 * k * min(1, q * 2)))
    if foot: d.text((x, y0 + len(rows) * rh + 10), foot, font=I(62), fill=A(CREAM, 245 * k * ease((t - 0.8 - len(rows) * 0.5) / 0.6)))
    return finish(im, L)

def board(t, dur, header, rows, foot=""):
    """quote board: (event, then, now, delta) rows tick in; delta in green with a down arrow"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 252 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0, rh = 140, 260, 120
    d.text((x, 160), header, font=M(26, 400), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    cols = (x, x + 520, x + 860, x + 1200)
    for j, h in enumerate(("", "then", "now", "")):
        if h: d.text((cols[j], 214), h, font=M(20, 400), fill=A(MUTE, 200 * k))
    for i, (ev, a, b, dl) in enumerate(rows):
        st = 0.3 + i * 0.3; q = ease((t - st) / 0.5); y = y0 + i * rh
        hair(d, x, y + rh - 20, 1500, (t - st) / 0.7, 50 * k, col=CREAM, width=1)
        d.text((cols[0] + 14 * (1 - q), y), ev, font=I(68), fill=A(CREAM, 255 * k * q))
        d.text((cols[1], y + 14), a, font=M(44, 400), fill=A(MUTE, 230 * k * q))
        d.text((cols[2], y + 14), "".join(roll(c, ease((t - st - 0.2) / 0.6)) for c in b), font=M(44, 600), fill=A(CREAM, 255 * k * q))
        q2 = ease((t - st - 0.5) / 0.4)
        tri(d, cols[3], y + 30, 26, 255 * k * q2); d.text((cols[3] + 40, y + 18), dl, font=M(38, 600), fill=A(GREEN, 255 * k * q2))
    if foot: d.text((x, y0 + len(rows) * rh + 20), foot, font=I(60), fill=A(CREAM, 245 * k * ease((t - 0.8 - len(rows) * 0.3) / 0.6)))
    return finish(im, L)

def ledger(t, dur, header, rows, foot=""):
    """sanctions ledger: (name, finding, penalty) rows, alarm-red rule writes under each penalty"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 252 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0, rh = 140, 270, 150
    d.text((x, 170), header, font=M(26, 400), fill=A(RED, 240 * k * ease(t / 0.5)))
    for i, (nm, what, pen) in enumerate(rows):
        st = 0.3 + i * 0.45; q = ease((t - st) / 0.5); y = y0 + i * rh
        d.text((x + 16 * (1 - q), y), nm, font=I(76), fill=A(CREAM, 255 * k * q))
        d.text((x + 4, y + 86), what, font=M(22, 400), fill=A(MUTE, 230 * k * q))
        fp = M(44, 600); pw = fp.getlength(pen)
        d.text((x + 1560 - pw, y + 16), pen, font=fp, fill=A(RED, 255 * k * ease((t - st - 0.3) / 0.4)))
        hair(d, x + 1560 - pw, y + 74, pw, (t - st - 0.4) / 0.5, 230 * k, col=RED, width=2)
        hair(d, x, y + rh - 18, 1560, (t - st) / 0.7, 45 * k, col=CREAM, width=1)
    if foot: d.text((x, y0 + len(rows) * rh + 14), foot, font=I(58), fill=A(CREAM, 245 * k * ease((t - 0.8 - len(rows) * 0.45) / 0.6)))
    return finish(im, L)

def versus(t, dur, la, va, lb, vb, sub=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 242 * k))
    L = blank(); d = ImageDraw.Draw(L)
    for j, (lab, v) in enumerate(((la, va), (lb, vb))):
        cx = 540 + j * 820; st = 0.2 + j * 0.7; q = ease((t - st) / 0.6)
        col = GREEN if j else CREAM
        d.text((cx - 300, 330 + 16 * (1 - q)), "".join(roll(c, q) for c in v), font=M(170, 600, 80), fill=A(col, 255 * k * q))
        hair(d, cx - 296, 600, 520, (t - st - 0.2) / 0.6, 220 * k, col=col, width=2)
        d.text((cx - 294, 624), lab, font=M(26, 500), fill=A(MUTE, 245 * k * ease((t - st - 0.3) / 0.5)))
    if sub: d.text((W // 2, 840), sub, font=I(66), fill=A(CREAM, 240 * k * ease((t - 1.6) / 0.6)), anchor="ma")
    return finish(im, L)

def tally(t, dur, header, items, foot="", tone="sodium"):
    """a strip of items (big, label) lighting up left to right"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 238 * k))
    col = RED if tone in ("red", "steel") else GREEN
    L = blank(); d = ImageDraw.Draw(L); n = len(items); x0, x1, y = 160, W - 160, 520
    d.text((x0, 220), header, font=M(26, 400), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    step = (x1 - x0) / max(1, n)
    for i, (big, lab) in enumerate(items):
        st = 0.3 + i * 0.25; q = ease((t - st) / 0.45); cx = x0 + step * i
        hair(d, cx + 10, y - 140, step - 60, (t - st) / 0.5, 220 * k, col=col, width=2)
        d.text((cx + 10, y - 128), big, font=M(84 if len(big) < 6 else 64, 600, 85), fill=A(CREAM, 255 * k * q))
        for j, ln in enumerate(_wrap(lab, M(22, 400), step - 60)):
            d.text((cx + 14, y + 4 + j * 34), ln, font=M(22, 400), fill=A(col, 245 * k * q))
    if foot: d.text((x0, y + 220), foot, font=I(64), fill=A(CREAM, 245 * k * ease((t - 0.6 - n * 0.25) / 0.6)))
    return finish(im, L)


# ------------------------------------------------------------------ THE SPEC SHEET signature kinds
def claims(t, dur, rows, header="What they said  /  what happened", upto=None, foot=""):
    """CLAIM / RECORD: each row puts his words (bone, Fraunces italic) on the left; the record slides in on the right in coral
    (contradiction) or lime (measured fact). rows = [(claim, record, tone)]"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 240 * k))
    L = blank(); d = ImageDraw.Draw(L); x0, x1, y0 = 150, W - 150, 250; n = len(rows) if upto is None else upto
    rh = min(170, int(560 / max(1, n)))
    d.text((x0, y0 - 80), header, font=M(24, 400), fill=A(MUTE, 235 * k * ease(t / 0.5)))
    hair(d, x0, y0 - 30, x1 - x0, t / 0.7, 200 * k, col=MUTE, width=1)
    mid = W // 2 + 40
    for i, (cl, rec_, tone) in enumerate(rows[:n]):
        y = y0 + i * rh; st = 0.25 + i * 0.5; q = ease((t - st) / 0.45); q2 = ease((t - st - 0.45) / 0.45)
        col = CORAL if tone in ("red", "steel", "coral") else LIME
        fc = I(54 if len(cl) < 34 else 44, True)
        for j, ln in enumerate(_wrap("\u201c" + cl + "\u201d", fc, mid - x0 - 70)[:2]):
            d.text((x0 + 14 * (1 - q), y + j * (fc.size + 6)), ln, font=fc, fill=A(CREAM, 255 * k * q))
        d.line((mid - 30, y + 6, mid - 30, y + rh - 26), fill=A(col, 200 * k * q2), width=3)
        fr = M(30 if len(rec_) < 40 else 25, 500)
        for j, ln in enumerate(_wrap(rec_, fr, x1 - mid)[:3]):
            d.text((mid + 18 * (1 - q2), y + 4 + j * (fr.size + 10)), ln, font=fr, fill=A(col, 255 * k * q2))
        hair(d, x0, y + rh - 12, x1 - x0, (t - st) / 0.6, 60 * k, col=MUTE, width=1)
    if foot: d.text((x0, y0 + n * rh + 30), foot, font=I(66), fill=A(CREAM, 245 * k * ease((t - 0.8 - n * 0.5) / 0.6)))
    return finish(im, L)

def drift(t, dur, pts, header="", foot="", lo=43.0, hi=47.2, mark=(46.82, "his high school record")):
    """THE DRIFT: a fence-line time scale (43 to 47 s) runs across the frame; each race drops on it as a post with its time and
    label, left (fast, gold) to right (slow, rust). A dashed post marks the 46.82 he ran in high school. pts = [(time, label)]"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 238 * k))
    L = blank(); d = ImageDraw.Draw(L); x0, x1, yb = 150, W - 150, 640
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    if header: d.text((x0, 170), header, font=I(64), fill=A(CREAM, 250 * k * ease(t / 0.5)))
    p = ease(t / 0.9)
    d.line((x0, yb, x0 + (x1 - x0) * p, yb), fill=A(CREAM, 200 * k), width=3)
    d.line((x0, yb + 26, x0 + (x1 - x0) * p, yb + 26), fill=A(CREAM, 90 * k), width=1)
    s = lo
    while s <= hi + 1e-6:
        x = X(s)
        if x <= x0 + (x1 - x0) * p:
            whole = abs(s - round(s)) < 1e-6
            d.line((x, yb - (26 if whole else 10), x, yb + 26), fill=A(CREAM, (190 if whole else 90) * k), width=2 if whole else 1)
            if whole: d.text((x, yb + 44), f"{int(round(s))}", font=M(22, 400), fill=A(MUTE, 220 * k), anchor="ma")
        s += 0.25
    if mark:
        q = ease((t - 0.6) / 0.6); xm = X(mark[0])
        for yy in range(yb - 300, yb, 16): d.line((xm, yy, xm, yy + 8), fill=A(MUTE, 200 * k * q), width=2)
        an = "ra" if xm > W - 420 else "la"; xo = -14 if an == "ra" else 12
        d.text((xm + xo, yb - 300), f"{mark[0]:.2f}", font=M(30, 600), fill=A(CREAM, 240 * k * q), anchor=an)
        d.text((xm + xo, yb - 258), mark[1], font=M(20, 400), fill=A(MUTE, 230 * k * q), anchor=an)
    tops = []
    for i, (v, lab) in enumerate(pts):
        st = 0.9 + i * 0.55; q = ease((t - st) / 0.45); x = X(v)
        if q <= 0: continue
        col = GOLD if v < 44.5 else RUST
        lvl = 0
        while any(abs(x - tx) < 210 and tl == lvl for tx, tl in tops): lvl += 1
        tops.append((x, lvl)); top = yb - 120 - lvl * 120
        d.line((x, yb, x, yb - (yb - top - 34) * q), fill=A(col, 255 * k), width=4)
        r = 8; d.ellipse((x - r, yb - r, x + r, yb + r), fill=A(col, 255 * k * q))
        ft = M(40, 700); tx = x - ft.getlength(f"{v:.2f}") / 2
        d.text((tx, top - 54 + 10 * (1 - q)), f"{v:.2f}", font=ft, fill=A(col, 255 * k * q))
        d.text((x, top - 6), lab, font=M(18, 400), fill=A(CREAM, 230 * k * q), anchor="ma")
    if foot: d.text((x0, yb + 130), foot, font=I(66, True), fill=A(CREAM, 245 * k * ease((t - 1.2 - len(pts) * 0.55) / 0.6)))
    return finish(im, L)

def clock(t, dur, value, where="", when=""):
    """a trackside clock: a big chalk time counts up from 0.00 like a trackside clock, venue + date in mono"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 232 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 118, 300
    tgt = float(value); p = ease(t / 1.1); cur = tgt * p
    s = f"{cur:0.2f}" if p < 1 else value
    f = M(260, 600)
    d.text((x, y), s, font=f, fill=A(SODIUM, 255 * k))
    bb = d.textbbox((x, y), value, font=f)
    hair(d, bb[0], bb[3] + 34, bb[2] - bb[0], (t - 0.6) / 0.6, 230 * k, col=SODIUM)
    if where: d.text((x + 4, bb[3] + 60), where, font=I(72), fill=A(CREAM, 255 * k * ease((t - 0.8) / 0.5)))
    if when: d.text((x + 6, bb[3] + 160), when, font=M(26, 400), fill=A(MUTE, 235 * k * ease((t - 1.0) / 0.5)))
    return finish(im, L)

K.KINDS.update(iname=iname, name=name, date=date, number=number, quote=quote, title=title, chapter=chapter, subs=subs,
               rec=rec, chart=chart, bars=bars, board=board, ledger=ledger, versus=versus, tally=tally, claims=claims, drift=drift, clock=clock)
K.source = source

if __name__ == "__main__":
    from qh_look import cover, grade
    out = "/tmp/claude-0/s/851109951036/scratchpad/qh/sf"; os.makedirs(out, exist_ok=True)
    bgs = [grade(cover(Image.open(p))).convert("RGBA") for p in sys.argv[1:]]
    T = [("drift", ([(43.40, "Olympic final"), (44.22, "June 2025"), (45.54, "8th, 2026"), (46.47, "nationals heat")],
                    "Two years, three seconds", "Within four tenths of his high school self.")),
         ("claims", ([("Due to some circumstances.", "His own post, April 2025", "coral"),
                      ("A small injury.", "His agent, same week", "coral"),
                      ("Makes more sense to focus on the 400.", "Same agent, days later", "coral")], "Why he left Grand Slam Track")),
         ("quote", ("I've never really been able to work on my foot speed because I'm fragile.", "Quincy Hall, Nightcap, August 2024", "fragile")),
         ("chapter", (4, "The gold, on one leg")), ("iname", ("Quincy Hall", "Olympic 400m champion", "Kansas City")),
         ("number", ("46.47", "16th overall at nationals", "July 2026  /  didn't make the final", "+3.07", "steel"))]
    ims = []
    for i, (kk, a) in enumerate(T):
        dur = 6.0 if kk != "drift" else 6.5; fr = bgs[i % len(bgs)].copy(); fr.alpha_composite(K.KINDS[kk](dur * 0.78, dur, *a)); fr.convert("RGB").save(f"{out}/{i}_{kk}.jpg", quality=88); ims.append(fr.convert("RGB").resize((640, 360)))
    s = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)))
    for i, x in enumerate(ims): s.paste(x, ((i % 2) * 640, (i // 2) * 360))
    s.save(f"{out}/sheet.jpg", quality=88); print("ok")
