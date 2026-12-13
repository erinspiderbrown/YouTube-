"""Running cheaters identity "NO READ" as animated overlay kinds (registers into modern.KINDS).
Timing-sheet motif: split tables where missing checkpoints print a red NO READ, race bibs as name tags, the painted
Boston course line (blue over yellow) drawing on under titles, a red grease-pencil ring that draws itself around a runner.
Type: Fraunces (display/quotes), IBM Plex Mono (splits, dates, sources), Space Grotesk (labels). Smooth eases, nothing slams."""
import sys, os, math
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import modern as K
from rc_look import ASPH, BIB, BLUE, YEL, RED, DIM, disp, ital, mono, lab, bib as _bib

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
            for i in range(size): d.line([0, H - size + i, W, H - size + i], fill=ASPH + (int(alpha * (i / size) ** 1.3),))
        elif kind == "left":
            for x in range(size + 300):
                a = alpha if x < size else int(alpha * (1 - (x - size) / 300) ** 1.5)
                d.line([x, 0, x, H], fill=ASPH + (a,))
        elif kind == "right":
            for x in range(size + 300):
                a = alpha if x < size else int(alpha * (1 - (x - size) / 300) ** 1.5)
                d.line([W - 1 - x, 0, W - 1 - x, H], fill=ASPH + (a,))
        elif kind == "top":
            for i in range(size): d.line([0, i, W, i], fill=ASPH + (int(alpha * (1 - i / size) ** 1.3),))
        _C[k] = im
    return _C[k]
def _wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) > maxw and cur: out.append(cur); cur = w_
        else: cur = s
    return out + [cur]
def cline(d, x, y, w, p, a=255):
    ww = int(w * max(0, min(1, p)))
    if ww <= 0: return
    d.rectangle([x, y, x + ww, y + 7], fill=A(BLUE, a)); d.rectangle([x, y + 9, x + ww, y + 14], fill=A(YEL, a))
def typed(s, p): return s[:int(round(len(s) * max(0, min(1, p))))]
def noread(d, xr, y, s, a, f=None):
    f = f or mono(34, "SemiBold"); tw = f.getlength(s)
    d.rectangle([xr - tw - 22, y - 2, xr, y + 44], outline=A(RED, a), width=3); d.text((xr - tw - 11, y), s, font=f, fill=A(RED, a))

# ------------------------------------------------------------------ kinds
def chapter(t, dur, num, ttl, sub=""):
    im = blank(); k = inout(t, dur, 0.55, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), ASPH + (int(240 * k),))); d = ImageDraw.Draw(im, "RGBA")
    for i in range(6):   # faint checkpoint ticks along the course line
        x = 150 + i * 152; a = 70 * k * ease((t - 0.3 - i * 0.08) / 0.4)
        d.line([x, 600, x, 612], fill=A(DIM, a), width=2)
    d.text((150, 400), f"PART {num}", font=mono(30, "SemiBold"), fill=A(YEL, 255 * k * ease(t / 0.4)))
    f = disp(130); off = 30 * (1 - ease((t - 0.15) / 0.7))
    d.text((146, 450 + off), ttl, font=f, fill=A(BIB, 255 * k * ease((t - 0.15) / 0.6)))
    cline(d, 150, 620, max(760, f.getlength(ttl)), ease((t - 0.35) / 1.0), 255 * k)
    if sub: d.text((150, 660), typed(sub, (t - 0.8) / 0.8), font=mono(28, "Regular"), fill=A(DIM, 255 * k))
    return im

def iname(t, dur, nm, role="", where=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad("bottom", int(205 * k), 400)); d = ImageDraw.Draw(im, "RGBA")
    x, y = 140, H - 250; f1 = disp(76); s = " · ".join(v for v in (role, where) if v)
    d.text((x, y + 20 * (1 - ease(t / 0.6))), nm, font=f1, fill=A(BIB, 255 * k * ease(t / 0.5)))
    cline(d, x + 2, y + 104, f1.getlength(nm), ease((t - 0.2) / 0.8), 255 * k)
    if s: d.text((x + 2, y + 134), s.upper(), font=mono(24), fill=A((214, 214, 208), 255 * k * ease((t - 0.6) / 0.5)))
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    im = blank(); k = inout(t, dur, 0.45, 0.45)
    im.alpha_composite(_grad("top", int(160 * k), 260)); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([96, 80, 96 + 8, 80 + 52 * ease(t / 0.4)], fill=A(YEL, 255 * k))
    d.text((122, 80), typed(text, (t - 0.1) / 0.6), font=mono(34, "SemiBold"), fill=A(BIB, 255 * k))
    if sub: d.text((124, 128), sub.upper(), font=mono(22, "Regular"), fill=A((205, 208, 214), 255 * k * ease((t - 0.6) / 0.5)))
    return im

def number(t, dur, value, label="", sub="", kicker=""):
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_grad("left", int(200 * k), 700)); d = ImageDraw.Draw(im, "RGBA")
    x, y0 = 150, 260; f = disp(220 if len(value) <= 7 else 160); p = ease(t / 0.9); shown = ""
    for i, c in enumerate(value):
        shown += str((int(t * 26) + i * 3) % 10) if (c.isdigit() and p < 1 and i >= int(p * len(value))) else c
    if kicker:
        col = RED if kicker.isupper() else YEL
        d.text((x + 4, y0 - 40), kicker.upper(), font=mono(26, "SemiBold"), fill=A(col, 255 * k))
    d.text((x, y0), shown, font=f, fill=A(BIB, 255 * k))
    cline(d, x + 6, y0 + 280, min(700, f.getlength(value)), ease((t - 0.4) / 0.8), 255 * k)
    if label: d.text((x + 6, y0 + 310), label, font=lab(42, 600), fill=A(BIB, 240 * k * ease((t - 0.3) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub.upper(), mono(24, "Regular"), 680)):
            d.text((x + 6, y0 + 372 + j * 36), ln, font=mono(24, "Regular"), fill=A((200, 204, 212), 255 * k * ease((t - 0.5) / 0.5)))
    return im
def label(t, dur, value, l1, l2="", px=0, py=0): return number(t, dur, value, l1, l2)

def splits(t, dur, title, rows, side="right", bibno=""):
    """timing sheet. rows [(checkpoint, value)]; value None -> NO READ, '!TEXT' -> red boxed TEXT. Rows arrive one by one."""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(side, int(225 * k), 760)); d = ImageDraw.Draw(im, "RGBA")
    w = 640; x = W - 160 - w if side == "right" else 160; n = len(rows); rowh = 66
    y = max(150, (H - (n * rowh + 110)) // 2)
    d.text((x, y), title.upper(), font=mono(26, "SemiBold"), fill=A(YEL, 255 * k))
    if bibno: d.text((x + w, y), f"BIB {bibno}", font=mono(26, "SemiBold"), fill=A(BIB, 255 * k), anchor="ra")
    cline(d, x, y + 44, w, ease(t / 0.7), 255 * k); y += 76
    step = max(0.35, min(0.8, (dur - 1.8) / max(1, n)))
    for i, (cp, v) in enumerate(rows):
        a = 255 * k * ease((t - 0.5 - i * step) / 0.35); yy = y + i * rowh
        if a <= 1: continue
        d.line([x, yy + rowh - 8, x + w, yy + rowh - 8], fill=A((80, 84, 90), a), width=1)
        d.text((x, yy + 6), cp, font=mono(34), fill=A(BIB, a))
        if v is None or v.startswith("!"): noread(d, x + w, yy + 6, "NO READ" if v is None else v[1:], a)
        else: d.text((x + w, yy + 6), v, font=mono(34, "SemiBold"), fill=A(BIB, a), anchor="ra")
    return im

def quote(t, dur, text, who="", hot=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    f = ital(62); lines = _wrap(text, f, 1400); lh = 76
    im.alpha_composite(_grad("bottom", int(235 * k), 300 + len(lines) * lh)); d = ImageDraw.Draw(im, "RGBA")
    y0 = H - 150 - len(lines) * lh; x = 200
    d.text((x - 70, y0 - 40), "“", font=disp(130), fill=A(YEL, 255 * k * ease(t / 0.4)))
    for j, ln in enumerate(lines): d.text((x, y0 + j * lh), ln, font=f, fill=A(BIB, 255 * k * ease((t - 0.15 - j * 0.14) / 0.5)))
    yy = y0 + len(lines) * lh + 24
    cline(d, x + 2, yy, 90, ease((t - 0.4) / 0.6), 255 * k)
    if who: d.text((x + 112, yy - 8), who.upper(), font=mono(24), fill=A((214, 214, 208), 255 * k * ease((t - 0.5) / 0.5)))
    return im

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    f = disp(78); lines = _wrap(headline, f, 1480); lh = 92
    im.alpha_composite(_grad("bottom", int(230 * k), 440)); d = ImageDraw.Draw(im, "RGBA")
    x, y0 = 150, H - 170 - len(lines) * lh
    d.text((x + 2, y0 - 52), kicker.upper(), font=mono(24, "SemiBold"), fill=A(YEL, 255 * k))
    for j, ln in enumerate(lines): d.text((x, y0 + j * lh), ln, font=f, fill=A(BIB, 255 * k * ease((t - 0.2 - j * 0.12) / 0.5)))
    cline(d, x + 4, y0 + len(lines) * lh + 18, 420, ease((t - 0.4) / 0.8), 255 * k)
    return im

_BIBC = {}
def bibcard(t, dur, num, nm="", sub="", side="left"):
    """a race bib slides up into the frame with the runner's name beside it"""
    im = blank(); k = inout(t, dur, 0.55, 0.5)
    im.alpha_composite(_grad("left" if side == "left" else "right", int(190 * k), 700)); d = ImageDraw.Draw(im, "RGBA")
    if (num, nm) not in _BIBC: _BIBC[(num, nm)] = _bib(num, 1.25, nm or None)
    b = _BIBC[(num, nm)]; p = ease(t / 0.8)
    rot = b.rotate(-4 + 3 * (1 - p), resample=Image.BICUBIC, expand=True)
    bx = 150 if side == "left" else W - 150 - rot.width; by = int(250 + 80 * (1 - p))
    if k < 1: rot = Image.fromarray(__import__("numpy").array(rot)); al = rot.getchannel("A").point(lambda v: int(v * k)); rot.putalpha(al)
    im.alpha_composite(rot, (bx, by))
    tx = bx if side == "left" else bx + rot.width - 640
    if sub:
        for j, ln in enumerate(_wrap(sub.upper(), mono(26, "Regular"), 640)):
            d.text((tx, by + rot.height + 40 + j * 40), ln, font=mono(26, "Regular"), fill=A((214, 214, 208), 255 * k * ease((t - 0.6) / 0.5)))
    return im

def ring(t, dur, x0, y0, x1, y1, text=""):
    """red grease-pencil ring draws itself around a runner, label beside it"""
    im = blank(); k = inout(t, dur, 0.2, 0.45); d = ImageDraw.Draw(im, "RGBA")
    p = ease(t / 0.9); a = 255 * k
    if p > 0: d.arc([x0, y0, x1, y1], 210, 210 + 360 * p, fill=A(RED, a), width=8)
    if p > 0.6: d.arc([x0 - 8, y0 + 5, x1 + 6, y1 - 3], 200, 200 + 300 * ((p - 0.6) / 0.4), fill=A(RED, a * 0.85), width=4)
    if text:
        f = mono(30, "SemiBold"); tw = f.getlength(text); tx = x1 + 30 if x1 + 30 + tw < W - 60 else x0 - 30 - tw; ty = y0 + 20
        aa = 255 * k * ease((t - 0.8) / 0.4)
        d.rectangle([tx - 12, ty - 8, tx + tw + 12, ty + 42], fill=A(ASPH, aa * 0.85)); d.text((tx, ty), text, font=f, fill=A(BIB, aa))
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
        d.text((x, y), w_, font=f, fill=A(BIB, 255 if t >= s - 0.05 else 120)); x += f.getlength(w_ + " ")
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 48, H - 50), text, font=mono(17, "Regular"), fill=A((215, 215, 215), 190 * k), anchor="ra")
    return im

K.KINDS.update(chapter=chapter, iname=iname, name=name, date=date, number=number, label=label, quote=quote, title=title,
               splits=splits, bibcard=bibcard, ring=ring, subs=subs, source=source)
K.source = source
