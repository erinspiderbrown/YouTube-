"""Jerome Young identity "THE SEALED TRANSCRIPT" as animated overlay kinds (registers into modern.KINDS).
Every graphic sits on a court-reporter margin (line numbers + double rule). Names arrive under a black redaction bar with a
brass edge that slides off. Quotes are typed on numbered lines; testimony gets an "A." Smooth eases only, nothing slams.
Type: Instrument Serif (display/quotes), Martian Mono (numbers, dates, labels), Bricolage Grotesque (data rows)."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import modern as K
from jy_look import INK, PAPER, BRASS, OX, DIM, BAR, disp, ital, mono, data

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
        elif kind == "left":
            for x in range(size + 300):
                a = alpha if x < size else int(alpha * (1 - (x - size) / 300) ** 1.5)
                d.line([x, 0, x, H], fill=INK + (a,))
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
def margin(d, x, y0, n, lh, a, start=1, g=1.0):
    """line numbers + double rule; g grows the rule downward 0->1"""
    for i in range(n):
        ai = a * ease(g * n - i)
        d.text((x - 22, y0 + i * lh + lh / 2), str(start + i), font=mono(20), fill=A(DIM, ai), anchor="rm")
    yb = y0 - 10 + (n * lh + 10) * g
    d.line([x, y0 - 10, x, yb], fill=A(PAPER, a * 0.55), width=1); d.line([x + 6, y0 - 10, x + 6, yb], fill=A(PAPER, a * 0.55), width=1)
def redact(d, box, cover, a=255):
    """black bar with brass hairlines; cover 1 = full, 0 = gone (slides off to the right)"""
    if cover <= 0.001: return
    x0, y0, x1, y1 = box; xs = x1 - (x1 - x0) * cover
    d.rectangle([xs, y0, x1, y1], fill=A(BAR, a)); d.line([xs, y0, x1, y0], fill=A(BRASS, a * 0.8), width=2); d.line([xs, y1, x1, y1], fill=A(BRASS, a * 0.8), width=2)
def typed(s, p): n = int(round(len(s) * max(0, min(1, p)))); return s[:n]

# ------------------------------------------------------------------ kinds
def chapter(t, dur, num, ttl, sub=""):
    """transcript page: PAGE nn / SEALED, numbered lines grow, title typed on line 5, sub in italic on line 7"""
    im = blank(); k = inout(t, dur, 0.55, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), INK + (int(236 * k),))); d = ImageDraw.Draw(im, "RGBA")
    x = 420; y0 = 150; lh = 62; n = 13; g = ease(t / 1.1)
    margin(d, x, y0, n, lh, 120 * k, 1, g)
    for i in range(n):
        w_ = (W - 360 - x - 40) * ease((t - 0.1 - i * 0.03) / 0.8)
        d.line([x + 40, y0 + i * lh + lh - 6, x + 40 + w_, y0 + i * lh + lh - 6], fill=A(PAPER, 14 * k), width=1)
    d.text((x + 40, 90), f"PAGE {int(num):02d}", font=mono(24, 500), fill=A(BRASS, 255 * k), anchor="lm")
    d.text((W - 360, 90), "SEALED", font=mono(24, 500), fill=A(DIM, 255 * k), anchor="rm")
    f = disp(128); tw = f.getlength(ttl); ty = y0 + 5 * lh + 10
    d.text((x + 40, ty), ttl, font=f, fill=A(PAPER, 255 * ease((t - 0.25) / 0.5) * k), anchor="ls")
    bb = d.textbbox((x + 40, ty), ttl, font=f, anchor="ls")
    redact(d, (bb[0] - 10, bb[1] - 8, bb[2] + 12, bb[3] + 10), 1 - ease((t - 0.45) / 0.8), 255 * k)
    if sub: d.text((x + 44, y0 + 7 * lh - 6), sub, font=ital(52), fill=A(DIM, 255 * ease((t - 0.9) / 0.6) * k), anchor="ls")
    return im

def iname(t, dur, nm, role="", where=""):
    """name on two numbered lines, lower left; the redaction bar slides off the name"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad("bottom", int(200 * k), 420)); d = ImageDraw.Draw(im, "RGBA")
    f1, f2 = disp(84), mono(24, 460); s = " · ".join(x for x in (role, where) if x)
    x, y, lh = 170, H - 280, 92
    margin(d, x, y, 2, lh, 190 * k, 12, ease(t / 0.6))
    d.text((x + 34, y + 2), nm, font=f1, fill=A(PAPER, 255 * k))
    if s: d.text((x + 36, y + lh + 34), s, font=f2, fill=A(BRASS, 255 * ease((t - 0.7) / 0.5) * k))
    bb = d.textbbox((x + 34, y + 2), nm, font=f1)
    redact(d, (bb[0] - 8, bb[1] - 8, bb[2] + 12, bb[3] + 10), 1 - ease((t - 0.25) / 0.9), 255 * k)
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    """top-left transcript head: brass tick, date typed in mono, place below"""
    im = blank(); k = inout(t, dur, 0.45, 0.45)
    im.alpha_composite(_grad("top", int(150 * k), 260)); d = ImageDraw.Draw(im, "RGBA")
    d.line([96, 76, 96, 76 + 64 * ease(t / 0.4)], fill=A(BRASS, 255 * k), width=3)
    d.text((118, 82), typed(text, (t - 0.1) / 0.6), font=mono(32, 540), fill=A(PAPER, 255 * k))
    if sub: d.text((120, 126), sub, font=mono(22), fill=A((205, 208, 214), 255 * ease((t - 0.6) / 0.5) * k))
    return im

def number(t, dur, value, label="", sub="", kicker=""):
    """big figure on a numbered margin (left): kicker in brass mono, digits roll then settle, label, sub"""
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_grad("left", int(190 * k), 720)); d = ImageDraw.Draw(im, "RGBA")
    x, y0 = 200, 240; f = disp(230 if len(value) <= 6 else 170); p = ease(t / 0.9); shown = ""
    for i, c in enumerate(value):
        shown += str((int(t * 28) + i * 3) % 10) if (c.isdigit() and p < 1 and i >= int(p * len(value))) else c
    margin(d, x, y0 - 40, 6, 96, 160 * k, 1, ease(t / 0.7))
    if kicker: d.text((x + 40, y0 - 30), kicker, font=mono(26, 560), fill=A(OX if kicker.isupper() and kicker in ("POSITIVE", "BANNED", "STRIPPED", "LIFETIME BAN", "EPO") else BRASS, 255 * k))
    d.text((x + 34, y0), shown, font=f, fill=A(PAPER, 255 * k))
    if label: d.text((x + 40, y0 + 290), label, font=data(40, 560), fill=A(PAPER, 240 * ease((t - 0.3) / 0.5) * k))
    if sub:
        for j, ln in enumerate(_wrap(sub, mono(24), 680)): d.text((x + 40, y0 + 352 + j * 36), ln, font=mono(24), fill=A((200, 204, 212), 255 * ease((t - 0.5) / 0.5) * k))
    return im
def label(t, dur, value, l1, l2="", px=0, py=0): return number(t, dur, value, l1, l2)

def quote(t, dur, text, who="", hot=""):
    """quote typed on numbered lines over the bottom of the frame"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    f = ital(64); lines = _wrap("“" + text + "”", f, 1460); lh = 80
    im.alpha_composite(_grad("bottom", int(235 * k), 260 + len(lines) * lh)); d = ImageDraw.Draw(im, "RGBA")
    y0 = H - 120 - len(lines) * lh; x = 200
    margin(d, x, y0, len(lines), lh, 170 * k, 1, ease(t / 0.6))
    if who: d.text((x + 40, y0 - 52), who, font=mono(24, 500), fill=A(BRASS, 255 * k))
    for j, ln in enumerate(lines): d.text((x + 40, y0 + j * lh + 4), ln, font=f, fill=A(PAPER, 255 * ease((t - 0.15 - j * 0.14) / 0.5) * k))
    return im

def testimony(t, dur, who, about, text):
    """full-frame testimony page: who (brass), [context] line, A. answer on numbered lines"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), INK + (int(205 * k),))); d = ImageDraw.Draw(im, "RGBA")
    x, y0, lh = 300, 300, 76; f = ital(62); lines = _wrap(text, f, 1240)
    margin(d, x, y0, len(lines) + 1, lh, 170 * k, 4, ease(t / 0.7))
    d.text((x + 40, y0 - 90), who, font=mono(24, 500), fill=A(BRASS, 255 * k))
    d.text((x + 40, y0 + lh / 2), "[" + about + "]", font=mono(26), fill=A(DIM, 255 * ease((t - 0.2) / 0.5) * k), anchor="lm")
    for j, ln in enumerate(lines):
        y = y0 + lh * (j + 1); a = 255 * ease((t - 0.5 - j * 0.18) / 0.5) * k
        if j == 0: d.text((x + 40, y + 8), "A.", font=mono(30, 600), fill=A(BRASS, a))
        d.text((x + 130, y), ln, font=f, fill=A(PAPER, a))
    return im

def ledger(t, dur, head, rows):
    """docket: [(date, event, status)] numbered rows arriving one by one; positive/banned/stripped/hidden in oxblood"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), INK + (int(222 * k),))); d = ImageDraw.Draw(im, "RGBA")
    x, y0, lh = 260, 280, 96; n = len(rows)
    d.text((x + 40, 160), head, font=disp(80), fill=A(PAPER, 255 * k))
    margin(d, x, y0, n, lh, 160 * k, 1, ease(t / 0.8))
    step = max(0.4, min(0.9, (dur - 2.0) / max(1, n)))
    for i, (dt, ev, st) in enumerate(rows):
        a = 255 * ease((t - 0.5 - i * step) / 0.45) * k; y = y0 + i * lh + lh / 2
        d.text((x + 40, y), dt, font=mono(28, 500), fill=A(DIM, a), anchor="lm")
        d.text((x + 380, y), ev, font=data(40, 560), fill=A(PAPER, a), anchor="lm")
        if st:
            col = OX if st.lower() in ("positive", "banned", "stripped", "hidden", "annulled", "secret") else BRASS
            tf = mono(24, 600); tw = tf.getlength(st.upper())
            d.rectangle([W - 280 - tw - 24, y - 24, W - 280, y + 24], outline=A(col, a), width=2)
            d.text((W - 280 - 12, y), st.upper(), font=tf, fill=A(col, a), anchor="rm")
        d.line([x + 40, y0 + (i + 1) * lh - 4, W - 280, y0 + (i + 1) * lh - 4], fill=A(PAPER, 22 * k * (a / 255 if k else 0)), width=1)
    return im
def board(t, dur, rows, head=""): return ledger(t, dur, head, [(r[0], r[1], r[2]) for r in rows])

def reveal(t, dur, before, after, sub=""):
    """centre: a redacted line; the bar slides off and `before` becomes `after` (e.g. 'ATHLETE A' -> 'JEROME YOUNG')"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), INK + (int(170 * k),))); d = ImageDraw.Draw(im, "RGBA")
    f = disp(150); sw = t > dur * 0.5; txt = after if sw else before
    tw = f.getlength(txt); x = (W - tw) / 2; y = H / 2 - 20
    margin(d, x - 70, y - 110, 2, 110, 150 * k, 7, ease(t / 0.6))
    d.text((x, y), txt, font=f, fill=A(PAPER, 255 * k), anchor="ls")
    bb = d.textbbox((x, y), txt, font=f, anchor="ls")
    cover = 1.0 if t < dur * 0.5 - 0.6 else (ease((dur * 0.5 - t) / 0.6) if not sw else 1 - ease((t - dur * 0.5) / 0.7))
    redact(d, (bb[0] - 14, bb[1] - 10, bb[2] + 16, bb[3] + 14), cover, 255 * k)
    if sub: d.text((W / 2, y + 90), sub, font=mono(26, 480), fill=A(BRASS, 255 * ease((t - dur * 0.5 - 0.4) / 0.5) * k), anchor="mm")
    return im

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    lines = _wrap(headline, disp(76), 1480)
    im.alpha_composite(_grad("bottom", int(230 * k), 420)); d = ImageDraw.Draw(im, "RGBA")
    x, y0, lh = 200, H - 150 - len(lines) * 86, 86
    margin(d, x, y0, len(lines), lh, 170 * k, 1, ease(t / 0.6))
    d.text((x + 40, y0 - 50), kicker, font=mono(24, 500), fill=A(BRASS, 255 * k))
    for j, ln in enumerate(lines): d.text((x + 40, y0 + j * lh), ln, font=disp(76), fill=A(PAPER, 255 * ease((t - 0.2 - j * 0.12) / 0.5) * k))
    return im

def subs(t, dur, words, size=44, y=950):
    im = blank()
    if not words: return im
    f = data(size, 520); groups, cur = [], []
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
        d.text((x, y), w_, font=f, fill=A(PAPER, 255 if t >= s - 0.05 else 120)); x += f.getlength(w_ + " ")
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 48, H - 50), text, font=mono(17), fill=A((215, 215, 215), 190 * k), anchor="ra")
    return im

K.KINDS.update(chapter=chapter, iname=iname, name=name, date=date, number=number, label=label, quote=quote, testimony=testimony,
               ledger=ledger, board=board, reveal=reveal, title=title, subs=subs, source=source)
K.source = source
