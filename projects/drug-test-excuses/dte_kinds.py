"""Drug-test excuses identity "THE PRINTOUT" as animated overlay kinds (registers into modern.KINDS).
Chapter cards are lab SAMPLE sheets: the chromatogram trace draws itself, the peak gets labelled with what the lab
found, then the athlete's CLAIMED SOURCE types in. Numbers are read off a printout, verdicts land as outlined result
flags. Type: Syne (display), Martian Mono (printout data), Fraunces Italic (quotes). Smooth eases, nothing slams."""
import sys, os, math
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import modern as K
from dte_look import BENCH, MINT, VIOLET, CORAL, AMBER, DIM, WHITE, disp, mono, ital, grid, trace, sample_label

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
            for i in range(size): d.line([0, H - size + i, W, H - size + i], fill=BENCH + (int(alpha * (i / size) ** 1.3),))
        elif kind in ("left", "right"):
            for x in range(size + 300):
                a = alpha if x < size else int(alpha * (1 - (x - size) / 300) ** 1.5)
                xx = x if kind == "left" else W - 1 - x
                d.line([xx, 0, xx, H], fill=BENCH + (a,))
        elif kind == "top":
            for i in range(size): d.line([0, i, W, i], fill=BENCH + (int(alpha * (1 - i / size) ** 1.3),))
        _C[k] = im
    return _C[k]
def _wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) > maxw and cur: out.append(cur); cur = w_
        else: cur = s
    return out + [cur]
def typed(s, p): return s[:int(round(len(s) * max(0, min(1, p))))]
def rule(d, x, y, w, p, a=255, c=VIOLET):
    ww = int(w * max(0, min(1, p)))
    if ww > 0: d.line([x, y, x + ww, y], fill=A(MINT, a * 0.55), width=2); d.line([x, y, x + min(ww, 60), y], fill=A(c, a), width=4)
def rflag(d, x, y, s, a, c=CORAL, sz=30, right=False):
    f = mono(sz, 800); tw = f.getlength(s)
    if right: x = x - tw - 36
    d.rectangle([x, y, x + tw + 36, y + sz + 26], outline=A(c, a), width=3); d.text((x + 18, y + 10), s, font=f, fill=A(c, a))
    return tw + 36

def chapter(t, dur, num, name, substance, claimed, verdict=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), BENCH + (int(236 * k),))); d = ImageDraw.Draw(im, "RGBA")
    a = 255 * k
    h1 = f"SAMPLE {int(num):02d}"; d.text((140, 150), h1, font=mono(28, 700), fill=A(VIOLET, a * ease(t / 0.4)))
    d.text((140 + mono(28, 700).getlength(h1) + 24, 150), typed("·  ADVERSE ANALYTICAL FINDING", (t - 0.2) / 0.6), font=mono(28, 400), fill=A(DIM, a))
    off = 24 * (1 - ease((t - 0.1) / 0.8))
    d.text((134, 200 + off), name, font=disp(112, 700), fill=A(WHITE, a * ease((t - 0.1) / 0.6)))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl); grid(g, 140, 420, 1180, 700)
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * k))); im.alpha_composite(gl); d = ImageDraw.Draw(im, "RGBA")
    p = ease((t - 0.3) / 1.2)
    pts = trace([(0.22, 30, 0.012), (0.48, 24, 0.01), (0.66, 210, 0.016), (0.84, 40, 0.012)], 140, 1180, 690, p=p)
    if len(pts) > 1:
        d.line(pts, fill=A(VIOLET, 60 * k), width=12, joint="curve"); d.line(pts, fill=A(VIOLET, a), width=4, joint="curve")
    q = ease((t - 1.2) / 0.4)
    if q > 0:
        x = 140 + 0.66 * 1040; d.line([(x, 466), (x, 410)], fill=A(MINT, 200 * k * q), width=2)
        d.text((x + 12, 384), substance.upper(), font=mono(26, 700), fill=A(MINT, a * q))
    if t > 1.5:
        d.text((140, 760), "CLAIMED SOURCE", font=mono(24, 700), fill=A(DIM, a * ease((t - 1.5) / 0.3)))
        d.text((136, 796), typed(claimed, (t - 1.7) / 0.9), font=ital(96), fill=A(AMBER, a))
    if verdict and t > 2.8: rflag(d, 1180, 140, verdict, a * ease((t - 2.8) / 0.3), right=True)
    return im

def iname(t, dur, nm, role="", where=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad("bottom", int(205 * k), 400)); d = ImageDraw.Draw(im, "RGBA")
    x, y = 140, H - 370; f1 = disp(74, 750); s = "  ·  ".join(v for v in (role, where) if v)
    d.text((x, y + 18 * (1 - ease(t / 0.6))), nm, font=f1, fill=A(WHITE, 255 * k * ease(t / 0.5)))
    rule(d, x + 2, y + 104, f1.getlength(nm), ease((t - 0.2) / 0.8), 255 * k)
    if s: d.text((x + 2, y + 124), typed(s.upper(), (t - 0.5) / 0.7), font=mono(22, 500), fill=A(MINT, 255 * k))
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    im = blank(); k = inout(t, dur, 0.45, 0.45)
    im.alpha_composite(_grad("top", int(225 * k), 300)); d = ImageDraw.Draw(im, "RGBA")
    d.text((110, 74), "COLLECTED", font=mono(18, 700), fill=A(VIOLET, 255 * k))
    d.text((110, 100), typed(text.upper(), (t - 0.1) / 0.6), font=mono(36, 700), fill=A(WHITE, 255 * k))
    rule(d, 112, 156, 380, ease((t - 0.2) / 0.7), 255 * k)
    if sub: d.text((112, 170), sub, font=mono(22), fill=A(MINT, 255 * k * ease((t - 0.6) / 0.5)))
    return im

def number(t, dur, value, label="", sub="", kicker=""):
    im = blank(); k = inout(t, dur, 0.5, 0.45)
    im.alpha_composite(_grad("left", int(210 * k), 720)); d = ImageDraw.Draw(im, "RGBA")
    x, y0 = 150, 290; f = disp(190 if len(value) <= 7 else 130, 600); p = ease(t / 0.9); shown = ""
    for i, c in enumerate(value):
        shown += str((int(t * 24) + i * 3) % 10) if (c.isdigit() and p < 1 and i >= int(p * len(value))) else c
    if kicker: d.text((x + 4, y0 - 40), kicker.upper(), font=mono(24, 700), fill=A(VIOLET, 255 * k))
    d.text((x, y0), shown, font=f, fill=A(WHITE, 255 * k))
    fw = f.getlength(value)
    rule(d, x + 6, y0 + 250, min(760, fw), ease((t - 0.4) / 0.8), 255 * k)
    if label: d.text((x + 6, y0 + 272), label, font=disp(42, 700), fill=A(WHITE, 240 * k * ease((t - 0.3) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, mono(22), 720)):
            d.text((x + 6, y0 + 336 + j * 34), ln, font=mono(22), fill=A(MINT, 255 * k * ease((t - 0.5) / 0.5)))
    return im

def rows(t, dur, title, rws, side="right", foot=""):
    """lab report fields: rows [(label, value)]; '!TEXT' -> coral result flag, '+TEXT' -> mint flag; rows print one by one"""
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    im.alpha_composite(_grad(side, int(228 * k), 780)); d = ImageDraw.Draw(im, "RGBA")
    w = 700; x = W - 150 - w if side == "right" else 150; n = len(rws); rowh = 70
    y = max(150, (H - (n * rowh + 110)) // 2)
    d.text((x, y), title.upper(), font=mono(24, 700), fill=A(VIOLET, 255 * k))
    rule(d, x, y + 44, w, ease(t / 0.7), 255 * k); y += 74
    step = max(0.35, min(0.8, (dur - 1.8) / max(1, n)))
    for i, (cp, v) in enumerate(rws):
        a = 255 * k * ease((t - 0.5 - i * step) / 0.35); yy = y + i * rowh
        if a <= 1: continue
        d.line([x, yy + rowh - 10, x + w, yy + rowh - 10], fill=A(MINT, a * 0.18), width=1)
        d.text((x, yy + 12), cp, font=mono(22, 600), fill=A(DIM, a))
        if v and v[0] in "!+": rflag(d, x + w, yy + 2, v[1:], a, CORAL if v[0] == "!" else MINT, 24, right=True)
        elif v: d.text((x + w, yy + 4), v, font=disp(36, 700), fill=A(WHITE, a), anchor="ra")
    if foot: d.text((x, y + n * rowh + 14), foot, font=mono(20), fill=A(DIM, 255 * k * ease((t - 0.6 - n * step) / 0.5)))
    return im

def quote(t, dur, text, who=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    f = ital(66); lines = _wrap(text, f, 1400); lh = 80
    im.alpha_composite(_grad("bottom", int(235 * k), 300 + len(lines) * lh)); d = ImageDraw.Draw(im, "RGBA")
    y0 = H - 170 - len(lines) * lh; x = 220
    d.line([(x - 36, y0 + 12), (x - 36, y0 + 12 + (len(lines) * lh - 10) * ease((t - 0.1) / 0.6))], fill=A(VIOLET, 255 * k), width=5)
    for j, ln in enumerate(lines):
        s = ("“" if j == 0 else "") + ln + ("”" if j == len(lines) - 1 else "")
        d.text((x, y0 + j * lh), s, font=f, fill=A(WHITE, 255 * k * ease((t - 0.15 - j * 0.14) / 0.5)))
    if who: d.text((x + 2, y0 + len(lines) * lh + 22), who.upper(), font=mono(20, 500), fill=A(MINT, 255 * k * ease((t - 0.5) / 0.5)))
    return im

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5)
    f = disp(76, 650); lines = _wrap(headline, f, 1480); lh = 92
    im.alpha_composite(_grad("bottom", int(230 * k), 440)); d = ImageDraw.Draw(im, "RGBA")
    x, y0 = 150, H - 170 - len(lines) * lh
    d.text((x + 2, y0 - 52), kicker.upper(), font=mono(24, 700), fill=A(VIOLET, 255 * k))
    for j, ln in enumerate(lines): d.text((x, y0 + j * lh), ln, font=f, fill=A(WHITE, 255 * k * ease((t - 0.2 - j * 0.12) / 0.5)))
    rule(d, x + 4, y0 + len(lines) * lh + 18, 420, ease((t - 0.4) / 0.8), 255 * k)
    return im

def peaks(t, dur, title_, a_lbl, a_val, b_lbl, b_val, foot=""):
    """two traces on one printout: a tiny measured peak vs a typical-positive peak (Lawson 0.65 vs ~37 ng/mL)"""
    im = blank(); k = inout(t, dur, 0.55, 0.5)
    im.alpha_composite(Image.new("RGBA", (W, H), BENCH + (int(232 * k),))); d = ImageDraw.Draw(im, "RGBA"); a = 255 * k
    d.text((160, 130), title_.upper(), font=mono(26, 700), fill=A(VIOLET, a))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); grid(ImageDraw.Draw(gl), 160, 220, 1760, 860)
    gl.putalpha(gl.getchannel("A").point(lambda v: int(v * k))); im.alpha_composite(gl); d = ImageDraw.Draw(im, "RGBA")
    p1 = ease((t - 0.3) / 1.1); p2 = ease((t - 1.6) / 1.1)
    big = 560; small = max(6, big * a_val / b_val)
    for pts, c, al in ((trace([(0.5, big, 0.02)], 160, 1760, 850, seed=7, p=p2), MINT, 0.55), (trace([(0.5, small, 0.02)], 160, 1760, 850, seed=3, p=p1), CORAL, 1.0)):
        if len(pts) > 1: d.line(pts, fill=A(c, a * al), width=4, joint="curve")
    xm = 160 + 0.5 * 1600
    if t > 1.2: d.text((xm + 90, 850 - small - 70), a_lbl, font=mono(26, 700), fill=A(CORAL, a * ease((t - 1.2) / 0.3)))
    if t > 2.6: d.text((xm + 40, 850 - big - 10), b_lbl, font=mono(26, 700), fill=A(MINT, a * 0.9 * ease((t - 2.6) / 0.3)))
    if foot and t > 3.2: d.text((160, 900), typed(foot, (t - 3.2) / 0.8), font=disp(52, 600), fill=A(WHITE, a))
    return im

def verdict(t, dur, text, sub="", c="coral"):
    im = blank(); k = inout(t, dur, 0.35, 0.45); d = ImageDraw.Draw(im, "RGBA")
    cc = CORAL if c == "coral" else MINT if c == "mint" else AMBER
    im.alpha_composite(_grad("right", int(170 * k), 560)); d = ImageDraw.Draw(im, "RGBA")
    s = 1 + 0.06 * (1 - ease(t / 0.45)); f = mono(int(52 * s), 800); tw = f.getlength(text); x = W - 160 - tw - 40; y = 420
    d.rectangle([x, y, x + tw + 40, y + 52 * s + 34], outline=A(cc, 255 * k), width=4); d.text((x + 20, y + 14), text, font=f, fill=A(cc, 255 * k))
    if sub: d.text((W - 160, y + 52 * s + 56), typed(sub, (t - 0.4) / 0.6), font=mono(24), fill=A(MINT, 255 * k), anchor="ra")
    return im

def subs(t, dur, words, size=42, y=950):
    im = blank()
    if not words: return im
    f = mono(size * 0.62, 500) if False else disp(size, 650); groups, cur = [], []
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
    d.text((W - 48, H - 50), text, font=mono(17), fill=A((215, 222, 220), 190 * k), anchor="ra")
    return im

K.KINDS.update(chapter=chapter, iname=iname, name=name, date=date, number=number, quote=quote, title=title,
               rows=rows, peaks=peaks, verdict=verdict, subs=subs, source=source)
K.source = source
