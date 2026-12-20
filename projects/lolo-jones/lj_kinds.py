"""Olympic billions identity "FLASHBULB vs SCOREBOARD" (from the heat-sheet kinds) as animated overlay kinds (registers into modern.KINDS). See ob_look.py.
Built from the Going Broke kinds (same names/signatures) restyled; adds `claim` (deck slide + audit mark) and `ticker`.
Same kind names/signatures as td_kinds.py so the build template reads the same, plus `email` and `doc` (paper sheets).
Smooth eases only. Red is a marker that wipes under words; black redaction bars hide what we don't show."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
from lj_look import S, M, COBALT, AUDIT, DECK, CHALK, STEEL, WHITE, INK, MUTE
RED = AUDIT; GREEN = COBALT; PAPER = CHALK
def N(sz, wght=600):
    """serif: Instrument Serif; wght<500 -> italic (his words / quotes)"""
    return S(sz * 0.92, italic=wght < 500)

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
        elif kind == "left": m = np.clip((0.75 - x) / 0.75, 0, 1) ** 1.3 + 0 * y
        elif kind == "right": m = np.clip((x - 0.25) / 0.75, 0, 1) ** 1.3 + 0 * y
        elif kind == "top": m = np.clip((0.42 - y) / 0.42, 0, 1) ** 1.6 + 0 * x
        else: m = 0.6 + 0.4 * np.clip(((x - .5) ** 2 + (y - .5) ** 2) / 0.5, 0, 1) + 0 * x * y
        _C[kind] = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    im = Image.new("RGBA", (W, H), INK + (0,)); im.putalpha(_C[kind].point(lambda v: int(v * alpha / 255))); return im
def _wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) > maxw and cur: out.append(cur); cur = w_
        else: cur = s
    return out + [cur]
def shadow(layer, radius=14, alpha=150, dy=4):
    a = layer.getchannel("A").filter(ImageFilter.GaussianBlur(radius)).point(lambda v: int(v * alpha / 255))
    sh = Image.new("RGBA", layer.size, INK + (0,)); sh.putalpha(a)
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(layer); return out
def finish(base, layer): base.alpha_composite(shadow(layer)); return base

def marker(d, x0, y0, x1, y1, p, a, col=RED):
    """red marker bar wiping left to right behind text"""
    xe = x0 + (x1 - x0) * ease(p)
    if xe > x0 + 1: d.rectangle([x0, y0, xe, y1], fill=A(col, a))
def redact(d, x0, y0, x1, y1, p, a):
    xe = x0 + (x1 - x0) * ease(p)
    if xe > x0 + 1: d.rectangle([x0, y0, xe, y1], fill=A((6, 6, 6), a))
def rule(d, x, y, w, p, a, col=RED, width=3):
    lw = int(w * ease(p))
    if lw > 0: d.line([x, y, x + lw, y], fill=A(col, a), width=width)

_PAPER = {}
def paper(w, h, seed=3):
    k = (w, h, seed)
    if k not in _PAPER:
        rng = np.random.default_rng(seed)
        base = np.ones((h, w, 3), np.float32) * np.array(PAPER, np.float32)
        n = rng.normal(0, 1, (h // 4 + 1, w // 4 + 1)).astype(np.float32)
        n = np.array(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) - 128
        fine = rng.normal(0, 4, (h, w)).astype(np.float32)
        y = np.linspace(-1, 1, h)[:, None]; x = np.linspace(-1, 1, w)[None, :]
        vig = 1 - 0.06 * (x ** 2 + y ** 2)
        # banknote guilloche: two families of fine interfering sine lines, faint banknote green
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        g1 = np.cos((yy + 18 * np.sin(xx / 61.0)) / 3.1); g2 = np.cos((xx * 0.6 - yy + 14 * np.sin(yy / 47.0)) / 3.7)
        gl = (np.clip(g1, 0.82, 1) - 0.82) / 0.18 + (np.clip(g2, 0.86, 1) - 0.86) / 0.14
        tint = (np.array(COBALT, np.float32) - base[0, 0]) * 0.22
        base = base + gl[..., None] * tint
        img = (base * vig[..., None] + (n * 0.25 + fine)[..., None]).clip(0, 255).astype(np.uint8)
        _PAPER[k] = Image.fromarray(img).convert("RGBA")
    return _PAPER[k].copy()
def sheet_on(im, sheet, cx, cy, t, dur, rot=-1.2):
    """slide a paper sheet up into place with a slight tilt and a real drop shadow"""
    k = inout(t, dur, 0.7, 0.5); p = ease(t / 0.8)
    s = sheet.rotate(rot * (0.4 + 0.6 * p), resample=Image.BICUBIC, expand=True)
    a = s.getchannel("A").point(lambda v: int(v * k)); s.putalpha(a)
    sh = Image.new("RGBA", s.size, INK + (0,)); sh.putalpha(s.getchannel("A").filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.75)))
    x = int(cx - s.width / 2); y = int(cy - s.height / 2 + 70 * (1 - p))
    im.alpha_composite(sh, (x + 10, y + 26)); im.alpha_composite(s, (x, y))
    return im

# ------------------------------------------------------------------ kinds
def iname(t, dur, nm, role="", where=""):
    """lower third: serif name, red rule above, mono role line"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 225 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, H - 240; dx = 14 * (1 - ease(t / 0.7))
    rule(d, x, y - 16, 70, t / 0.6, 220 * k, col=STEEL, width=2)
    d.text((x + dx, y), nm, font=N(72, 560), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    sub = "  /  ".join(v for v in (role, where) if v)
    if sub: d.text((x + dx * 1.5, y + 92), sub, font=M(26, 450), fill=A(STEEL, 235 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    """file-stamp top left: mono date line, then a serif label"""
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("top", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 84; dx = 12 * (1 - ease(t / 0.6))
    n = int(len(text) * ease(t / 0.7))   # types on
    d.text((x + dx, y), text[:n], font=M(28, 500), fill=A(STEEL, 240 * k))
    if sub: d.text((x + dx, y + 42), sub, font=N(60, 560), fill=A(WHITE, 255 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)

def number(t, dur, value, label="", sub="", tone="ink"):
    """big serif numeral with a red marker wiping under it"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 240 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 118, 230
    f = N(300 if len(value) <= 4 else 220 if len(value) <= 7 else 150, 600)
    bb = d.textbbox((x, y0), value, font=f)
    rule(d, bb[0], bb[3] + 18, bb[2] - bb[0], (t - 0.25) / 0.7, 235 * k, col={'red': RED, 'strike': RED, 'green': GREEN}.get(tone, WHITE), width=6)
    q = ease(t / 0.7); d.text((x, y0 + 14 * (1 - q)), value, font=f, fill=A(WHITE, 255 * k * q))
    if tone == 'strike' and t > 0.9: d.line([bb[0] - 10, (bb[1] + bb[3]) // 2 + 10, bb[0] - 10 + (bb[2] - bb[0] + 20) * ease((t - 0.9) / 0.5), (bb[1] + bb[3]) // 2 + 10], fill=A(RED, 240 * k), width=10)
    yb = bb[3] + 30
    if label: d.text((x + 6, yb), label, font=N(52, 560), fill=A(WHITE, 255 * k * ease((t - 0.35) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, M(26, 450), 820)):
            d.text((x + 6, yb + 76 + j * 40), ln, font=M(26, 450), fill=A(STEEL, 230 * k * ease((t - 0.55) / 0.5)))
    return finish(im, L)

def quote(t, dur, text, who="", mark=None):
    """serif quote, centred, lines rise in; `mark` = a phrase in the quote that gets the red marker"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 238 * k))
    L = blank(); d = ImageDraw.Draw(L); f = N(78, 470); lines = _wrap(text, f, 1400); lh = 100
    y0 = (H - len(lines) * lh) // 2 - 40
    M_ = blank(); dm = ImageDraw.Draw(M_)
    for j, ln in enumerate(lines):
        s = ("“" if j == 0 else "") + ln + ("”" if j == len(lines) - 1 else "")
        q = ease((t - 0.1 - j * 0.14) / 0.6); yy = y0 + j * lh + 16 * (1 - q)
        if mark and mark.lower() in s.lower():
            w0 = f.getlength(s); i = s.lower().index(mark.lower())
            xs = W / 2 - w0 / 2 + f.getlength(s[:i]); xe = xs + f.getlength(s[i:i + len(mark)])
            rule(dm, xs, yy + 96, xe - xs, (t - 0.8) / 0.7, 240 * k, col=WHITE, width=4)
        d.text((W // 2, yy), s, font=f, fill=A(WHITE, 255 * k * q), anchor="ma")
    if who:
        yy = y0 + len(lines) * lh + 44; rule(d, W // 2 - 35, yy - 8, 70, (t - 0.4) / 0.5, 200 * k, col=STEEL, width=2)
        d.text((W // 2, yy + 16), who, font=M(26, 450), fill=A(STEEL, 235 * k * ease((t - 0.5) / 0.5)), anchor="ma")
    im.alpha_composite(M_)
    return finish(im, L)

def statement(t, dur, who, when, lines, lit=()):
    """an official statement on a paper sheet: header in mono, serif body; the lit lines get the red marker"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 220 * k))
    fb = N(50, 450); pw = 1260; ph = 250 + len(lines) * 74
    sh = paper(pw, ph); d = ImageDraw.Draw(sh)
    d.text((70, 60), who, font=M(28, 600), fill=A(INK, 255)); d.text((70, 104), when, font=M(22, 450), fill=A(MUTE, 255))
    d.line([70, 150, pw - 70, 150], fill=A(INK, 120), width=2)
    step = max(0.15, min(0.45, (dur - 2.2) / max(1, len(lines))))
    for i, ln in enumerate(lines):
        y = 182 + i * 74; q = ease((t - 0.6 - i * step) / 0.5)
        pm = (t - 0.9 - len(lines) * step) / 0.6
        if i in lit:
            marker(d, 60, y + 2, 70 + fb.getlength(ln) + 10, y + 68, pm, 255)
        d.text((70, y), ln, font=fb, fill=A(PAPER if (i in lit and pm > 0.6) else INK, 255 * q))
    return sheet_on(im, sh, W // 2, H // 2, t, dur)

def email(t, dur, frm, to, subj, when, body=(), redact_lines=()):
    """an email printout on paper: header fields type on, body lines below; redact_lines get black bars"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 220 * k))
    pw = 1320; ph = 330 + max(1, len(body)) * 64
    sh = paper(pw, ph, seed=7); d = ImageDraw.Draw(sh); fm = M(26, 450); fh = M(26, 650)
    rows = [("From", frm), ("To", to), ("Date", when), ("Subject", subj)]
    for i, (a_, b_) in enumerate(rows):
        y = 56 + i * 46; n = int(len(b_) * ease((t - 0.3 - i * 0.25) / 0.6))
        d.text((70, y), a_ + ":", font=fh, fill=A(MUTE, 255)); d.text((250, y), b_[:n], font=fh if a_ == "Subject" else fm, fill=A(INK, 255))
    d.line([70, 250, pw - 70, 250], fill=A(INK, 110), width=2)
    for i, ln in enumerate(body):
        y = 280 + i * 64; q = ease((t - 1.4 - i * 0.2) / 0.5)
        if i in redact_lines: redact(d, 70, y + 8, 70 + min(pw - 140, 40 + 22 * len(ln)), y + 46, (t - 1.4 - i * 0.2) / 0.5, 255)
        else: d.text((70, y), ln, font=N(44, 450), fill=A(INK, 255 * q))
    return sheet_on(im, sh, W // 2, H // 2, t, dur, rot=1.0)

def doc(t, dur, header, lines, lit=()):
    return statement(t, dur, header, "", lines, lit)

def post(t, dur, top, bottom, caption=""):
    """file line lower left: mono '<source> / <date>', serif label, optional serif line"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 235 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 590; dx = 14 * (1 - ease(t / 0.7))
    d.text((x + dx, y), top, font=M(26, 500), fill=A(STEEL, 235 * k * ease(t / 0.5)))
    fb = N(64, 580); lines = _wrap(bottom, fb, 760)
    for j, ln in enumerate(lines): d.text((x + dx, y + 44 + j * 74), ln, font=fb, fill=A(WHITE, 255 * k * ease((t - 0.15) / 0.5)))
    if caption:
        for j, ln in enumerate(_wrap(caption, N(46, 420), 760)):
            d.text((x, y + 64 + len(lines) * 74 + 16 + j * 58), ln, font=N(46, 420), fill=A(WHITE, 225 * k * ease((t - 0.45) / 0.6)))
    return finish(im, L)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 220 * k))
    L = blank(); d = ImageDraw.Draw(L); f = N(88, 600); lines = _wrap(headline, f, 1450); lh = 98
    x, y0 = 120, H - 150 - len(lines) * lh
    d.text((x + 2, y0 - 50), kicker, font=M(26, 500), fill=A(STEEL, 235 * k * ease(t / 0.5)))
    for j, ln in enumerate(lines):
        q = ease((t - 0.15 - j * 0.12) / 0.55); d.text((x, y0 + j * lh + 12 * (1 - q)), ln, font=f, fill=A(WHITE, 255 * k * q))
    return finish(im, L)

def chapter(t, dur, num, ttl):
    """chapter card: mono 'Part N', serif title, a perforated rule that tears across under the title"""
    im = blank(); k = inout(t, dur, 0.5, 0.6); im.alpha_composite(scrim("full", 245 * k))
    L = blank(); d = ImageDraw.Draw(L); q = ease(t / 0.8)
    d.text((W // 2, 400), f"Part {int(num)}", font=M(30, 500), fill=A(STEEL, 255 * k * q), anchor="ma")
    f = N(118, 600); y = 466 + 10 * (1 - ease((t - 0.2) / 0.6)); tw = f.getlength(ttl)
    d.text((W // 2, y), ttl, font=f, fill=A(WHITE, 255 * k * ease((t - 0.2) / 0.6)), anchor="ma")
    pe = ease((t - 0.45) / 0.8); x0 = W / 2 - tw / 2; n = int((tw / 14) * pe)
    for i in range(n): d.ellipse([x0 + i * 14, y + 168, x0 + i * 14 + 5, y + 173], fill=A(STEEL, 220 * k))
    return finish(im, L)

def subs(t, dur, words, size=40, y=966):
    im = blank()
    if not words: return im
    f = N(size + 4, 520); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 50 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    im.alpha_composite(scrim("bottom", 130)); L = blank(); d = ImageDraw.Draw(L)
    txt = " ".join(x[0] for x in g); x = (W - f.getlength(txt)) / 2
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(WHITE, 255 if t >= s - 0.05 else 125)); x += f.getlength(w_ + " ")
    return finish(im, L)

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 44, H - 46), text, font=M(18, 450), fill=A((228, 232, 240), 175 * k), anchor="ra")
    return im

def rec(t, dur, *a): return blank()

def torn(w, h, seed=5, tooth=18):
    """receipt strip with zig-zag torn top and bottom edges"""
    sh = paper(w, h, seed); m = Image.new("L", (w, h), 255); d = ImageDraw.Draw(m)
    pts_t = [(0, 0)] + [(x, (tooth // 2) * ((x // tooth) % 2)) for x in range(0, w + tooth, tooth // 1)] + [(w, 0)]
    d.polygon([(x, 0) for x in range(0, w + 1, w)] + [(w, 0)], fill=255)
    for x in range(0, w, tooth):
        d.polygon([(x, 0), (x + tooth, 0), (x + tooth // 2, tooth // 2)], fill=0)
        d.polygon([(x, h), (x + tooth, h), (x + tooth // 2, h - tooth // 2)], fill=0)
    sh.putalpha(m); return sh

def receipt(t, dur, header, items, total_label="", total="", sub="", x=None):
    """a receipt that prints down line by line. items = [(label, amount, sign)] sign '+' green, '-' struck in red, '' ink.
    total line at the bottom. Sits right of centre over a left-darkened frame."""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 200 * k))
    rw = 760; lh = 66; rh = 230 + len(items) * lh + (120 if total else 0) + (60 if sub else 0)
    sh = torn(rw, rh, seed=11); d = ImageDraw.Draw(sh); fm = M(30, 500); fb = M(30, 600)
    d.text((rw // 2, 50), header, font=M(28, 600), fill=A(INK, 255), anchor="ma")
    for i in range(0, rw - 80, 16): d.text((40 + i, 100), "-", font=M(24, 400), fill=A(MUTE, 255))
    step = max(0.2, min(0.55, (dur - 2.6) / max(1, len(items) + 1)))
    for i, (lab, amt, sg) in enumerate(items):
        y = 150 + i * lh; q = ease((t - 0.5 - i * step) / 0.35)
        if q <= 0: continue
        col = GREEN if sg == "+" else RED if sg == "-" else INK
        d.text((48, y), lab, font=fm, fill=A(INK, 255 * q)); d.text((rw - 48, y), amt, font=fb, fill=A(col, 255 * q), anchor="ra")
        if sg == "-":
            ps = ease((t - 0.8 - i * step) / 0.35); aw = fb.getlength(amt)
            if ps > 0: d.line([rw - 52 - aw, y + 23, rw - 52 - aw + (aw + 8) * ps, y + 23], fill=A(RED, 200), width=3)
            if ps > 0.5: d.text((rw - 62 - aw, y), "-", font=fb, fill=A(RED, 255), anchor="ra")
    yt = 150 + len(items) * lh + 10
    if total:
        q = ease((t - 0.6 - len(items) * step) / 0.45)
        for i in range(0, rw - 80, 16): d.text((40 + i, yt), "=", font=M(24, 400), fill=A(MUTE, 255 * q))
        d.text((48, yt + 40), total_label, font=M(32, 600), fill=A(INK, 255 * q))
        d.text((rw - 48, yt + 30), total, font=N(56, 600), fill=A(INK, 255 * q), anchor="ra")
    if sub:
        d.text((rw // 2, rh - 70), sub, font=M(22, 400), fill=A(MUTE, 255 * ease((t - 1.2 - len(items) * step) / 0.5)), anchor="ma")
    # print-down reveal
    pr = ease(t / max(0.8, 0.5 + len(items) * step + 0.6))
    reveal = Image.new("L", sh.size, 0); ImageDraw.Draw(reveal).rectangle([0, 0, rw, int(rh * (0.25 + 0.75 * pr))], fill=255)
    sh.putalpha(Image.fromarray(np.minimum(np.array(sh.getchannel("A")), np.array(reveal))))
    return sheet_on(im, sh, x or int(W * 0.64), H // 2, t, dur, rot=-0.8)



def deckslide(w, h):
    """graphite investor-deck slide with a hairline border"""
    sl = Image.new("RGBA", (w, h), DECK + (246,)); d = ImageDraw.Draw(sl)
    d.rectangle([0, 0, w - 1, h - 1], outline=A(STEEL, 70), width=2)
    return sl

def claim(t, dur, slide, text, src="", verdict="", note="", mode="strike"):
    """Ohanian's pitch as a deck slide (cobalt slide counter, serif italic claim), then the audit lands:
    mode 'strike' = vermilion line through the claim; 'circle' = hand-drawn ellipse; verdict = vermilion margin note."""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 230 * k))
    f = S(84, italic=True); lines = _wrap(text, f, 1380 - 140)
    sw, sh_ = 1380, 270 + len(lines) * 98; sl = deckslide(sw, sh_); d = ImageDraw.Draw(sl)
    d.text((64, 52), slide, font=M(24, 520), fill=A(COBALT, 255)); d.line([64, 98, 64 + 70, 98], fill=A(COBALT, 255), width=4)
    y0 = 140
    for j, ln in enumerate(lines):
        q = ease((t - 0.35 - j * 0.12) / 0.5); d.text((64, y0 + j * 98 + 10 * (1 - q)), ln, font=f, fill=A(CHALK, 255 * q))
    if src: d.text((64, sh_ - 64), src, font=M(22, 450), fill=A(STEEL, 255 * ease((t - 0.6) / 0.5)))
    pa = (t - max(1.4, dur * 0.42)) / 0.55
    if pa > 0 and mode == "strike":
        for j, ln in enumerate(lines):
            lw = f.getlength(ln); yy = y0 + j * 98 + 52
            pp = ease(pa * 1.6 - j * 0.35)
            if pp > 0: d.line([58, yy, 58 + (lw + 14) * pp, yy - 4], fill=A(AUDIT, 255), width=7)
    if pa > 0 and mode == "circle":
        lw = max(f.getlength(x) for x in lines); bb = [36, y0 - 24, 64 + lw + 34, y0 + len(lines) * 98 + 18]
        n = int(120 * ease(pa)); import math
        cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2; rx, ry = (bb[2] - bb[0]) / 2, (bb[3] - bb[1]) / 2
        pts = [(cx + rx * math.cos(-2.4 + 6.5 * i / 120) * (1 + 0.02 * math.sin(i)), cy + ry * math.sin(-2.4 + 6.5 * i / 120)) for i in range(n)]
        if len(pts) > 1: d.line(pts, fill=A(AUDIT, 255), width=6, joint="curve")
    x = int(W / 2 - sw / 2); y = int(H / 2 - sh_ / 2 - 40) + int(40 * (1 - ease(t / 0.7)))
    sl.putalpha(sl.getchannel("A").point(lambda v: int(v * k)))
    sh = Image.new("RGBA", sl.size, INK + (0,)); sh.putalpha(sl.getchannel("A").filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .8)))
    im.alpha_composite(sh, (x + 8, y + 24)); im.alpha_composite(sl, (x, y))
    if verdict and pa > 0.3:
        L = blank(); dl = ImageDraw.Draw(L); q = ease((pa - 0.3) / 0.6)
        vy = y + sh_ + 34; dl.text((x + 64, vy + 8 * (1 - q)), verdict, font=S(64), fill=A(AUDIT, 255 * q * k))
        if note: dl.text((x + 66, vy + 84), note, font=M(24, 450), fill=A(STEEL, 235 * q * k))
        im = finish(im, L)
    return im

def ticker(t, dur, frm, to, label="", sub="", fmt="{:,.0f}", tone="claim"):
    """a counter that rolls (smooth ease, no slam) from frm to to; cobalt when it's his number, vermilion for reality"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 240 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 118, 260; p = ease(t / max(0.8, dur * 0.5))
    v = frm + (to - frm) * p; s = fmt.format(v); col = COBALT if tone == "claim" else AUDIT
    f = S(260); d.text((x, y0), s, font=f, fill=A(WHITE, 255 * k)); bb = d.textbbox((x, y0), s, font=f)
    rule(d, x + 4, bb[3] + 22, bb[2] - bb[0], (t - 0.2) / 0.8, 240 * k, col=col, width=6)
    if label: d.text((x + 6, bb[3] + 46), label, font=S(58), fill=A(WHITE, 255 * k * ease((t - 0.3) / 0.5)))
    if sub: d.text((x + 8, bb[3] + 126), sub, font=M(24, 450), fill=A(STEEL, 230 * k * ease((t - 0.5) / 0.5)))
    return finish(im, L)

K.KINDS.update(claim=claim, ticker=ticker, receipt=receipt, iname=iname, name=name, date=date, number=number, quote=quote, statement=statement, post=post, email=email,
               doc=doc, title=title, chapter=chapter, subs=subs, source=source, rec=rec)
K.source = source

def heat(t, dur, header, sub, rows, mark=(), note="", cols=("", "", "")):
    """an official heat sheet on paper: rows print down one by one (rank, name, time, mark).
    rows in `mark` get a red pencil circle round the time; `note` is a red margin note under the sheet."""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 215 * k))
    pw = 1240; lh = 62; ph = 250 + len(rows) * lh + 40
    sh = paper(pw, ph, seed=9); d = ImageDraw.Draw(sh)
    d.text((64, 50), header, font=M(28, 600), fill=A(INK, 255)); d.text((64, 92), sub, font=M(22, 450), fill=A(MUTE, 255))
    d.line([64, 140, pw - 64, 140], fill=A(INK, 140), width=2)
    for j, c in enumerate(cols):
        if c: d.text(((64, 150, pw - 64)[j], 156), c, font=M(18, 450), fill=A(MUTE, 255), anchor=("la", "la", "ra")[j])
    step = max(0.12, min(0.32, (dur - 2.4) / max(1, len(rows))))
    for i, r in enumerate(rows):
        y = 196 + i * lh; q = ease((t - 0.5 - i * step) / 0.3)
        if q <= 0: continue
        rk, nm, tm = r[0], r[1], r[2]; flag = r[3] if len(r) > 3 else ""
        col = A(INK, 255 * q)
        d.text((64, y), str(rk), font=M(30, 500), fill=col)
        d.text((150, y), nm, font=M(30, 450), fill=col)
        d.text((pw - 64, y), tm, font=M(32, 600), fill=col, anchor="ra")
        if flag: d.text((pw - 230, y + 4), flag, font=M(24, 600), fill=A(COBALT if flag in ("Q", "q", "SB") else MUTE, 255 * q), anchor="ra")
        if i < len(rows) - 1: d.line([64, y + lh - 10, pw - 64, y + lh - 10], fill=A(INK, 30), width=1)
    pm = (t - 0.7 - len(rows) * step) / 0.6
    if pm > 0:
        import math
        for i in mark:
            y = 196 + i * lh; tw = M(32, 600).getlength(rows[i][2]); cx = pw - 64 - tw / 2; cy = y + 20
            rx, ry = tw / 2 + 26, 30; n = int(90 * ease(pm))
            pts = [(cx + rx * math.cos(-2.2 + 6.6 * a / 90) * (1 + 0.03 * math.sin(a * .7)), cy + ry * math.sin(-2.2 + 6.6 * a / 90)) for a in range(n)]
            if len(pts) > 1: d.line(pts, fill=A(AUDIT, 235), width=5, joint="curve")
    im = sheet_on(im, sh, W // 2, H // 2 - (30 if note else 0), t, dur, rot=-0.9)
    if note and pm > 0.4:
        L = blank(); dl = ImageDraw.Draw(L); q = ease((pm - 0.4) / 0.6)
        dl.text((W // 2 - pw // 2 + 40, H // 2 - 30 + ph // 2 + 30 + 8 * (1 - q)), note, font=S(54, italic=True), fill=A(AUDIT, 255 * q * k))
        im = finish(im, L)
    return im

def gap(t, dur, title_, runners, dist=100, note=""):
    """where everybody is when the winner hits the line: a top-down straight, finish line on the right; each runner
    (label, time) slides in to dist*(t_win/t) metres; the last one gets a red pencil bracket with the gap in metres."""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 238 * k))
    L = blank(); d = ImageDraw.Draw(L)
    x0, x1 = 170, 1760; n = len(runners); lane = 92; y0 = 540 - n * lane // 2 + 40
    tw = min(r[1] for r in runners)
    d.text((x0, y0 - 150), title_, font=S(58), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    for i in range(n + 1):
        yy = y0 + i * lane; lw = (x1 - x0) * ease((t - 0.1) / 0.8)
        d.line([x0, yy, x0 + lw, yy], fill=A(STEEL, 90 * k), width=2)
    for m_ in range(0, dist + 1, 10):
        xx = x0 + (x1 - x0) * m_ / dist
        d.text((xx, y0 - 52), f"{m_}", font=M(20, 450), fill=A(STEEL, 170 * k * ease((t - 0.4) / 0.5)), anchor="ma")
    d.line([x1, y0 - 20, x1, y0 + n * lane + 8], fill=A(WHITE, 230 * k), width=4)
    run = ease((t - 0.6) / 1.6); last = None
    for i, (lab, tm) in enumerate(runners):
        pos = dist * tw / tm; xx = x0 + (x1 - x0) * pos / dist * run; yy = y0 + i * lane + lane // 2
        slow = tm == max(r[1] for r in runners)
        d.ellipse([xx - 13, yy - 13, xx + 13, yy + 13], fill=A(AUDIT if slow else WHITE, 255 * k))
        d.text((x0 - 24, yy - 18), lab, font=M(24, 500), fill=A(WHITE, 235 * k), anchor="ra")
        d.text((xx - 26, yy - 16), f"{tm:.2f}", font=M(22, 450), fill=A(STEEL, 230 * k * run), anchor="ra")
        if slow: last = (xx, yy, pos)
    if last and run > 0.98:
        q = ease((t - 2.4) / 0.6); xx, yy, pos = last; gm = dist - pos
        xe = xx + (x1 - xx) * q
        d.line([xx + 18, yy + 34, xe, yy + 34], fill=A(AUDIT, 240 * k), width=5)
        d.line([xx + 18, yy + 22, xx + 18, yy + 46], fill=A(AUDIT, 240 * k), width=5)
        if q > 0.95: d.line([x1, yy + 22, x1, yy + 46], fill=A(AUDIT, 240 * k), width=5)
        d.text(((xx + x1) / 2, yy - 78), f"{gm:.0f} meters back", font=S(48, italic=True), fill=A(AUDIT, 255 * k * q), anchor="ma")
    if note: d.text((x0, y0 + n * lane + 70), note, font=M(22, 450), fill=A(STEEL, 220 * k * ease((t - 1.0) / 0.5)))
    return finish(im, L)

def split(t, dur, la, va, lb, vb, sub=""):
    """two times side by side; the left is the official one, the right gets the red pencil"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 240 * k))
    L = blank(); d = ImageDraw.Draw(L); sz = 230
    while sz > 120 and max(d.textlength(v, font=S(sz)) for v in (va, vb)) > W * 0.36: sz -= 8
    f = S(sz)
    for j, (lab, v) in enumerate(((la, va), (lb, vb))):
        cx = W * (0.30 + 0.40 * j); q = ease((t - 0.2 - j * 0.5) / 0.6)
        d.text((cx, 330 + 16 * (1 - q)), v, font=f, fill=A(WHITE, 255 * k * q), anchor="ma")
        d.text((cx, 640), lab, font=M(28, 500), fill=A(STEEL, 240 * k * q), anchor="ma")
        if j: 
            bb = d.textbbox((cx, 330), v, font=f, anchor="ma")
            rule(d, bb[0], bb[3] + 20, bb[2] - bb[0], (t - 1.2) / 0.6, 240 * k, col=AUDIT, width=7)
    d.line([W // 2, 360, W // 2, 600], fill=A(STEEL, 120 * k), width=2)
    if sub: d.text((W // 2, 760), sub, font=S(52, italic=True), fill=A(WHITE, 240 * k * ease((t - 1.6) / 0.5)), anchor="ma")
    return finish(im, L)

K.KINDS.update(heat=heat, gap=gap, split=split)



def flow(t, dur, header, total_label, total, rows, note=""):
    """FLASHBULB vs SCOREBOARD money split: a statement on banknote paper; the total prints first, then each recipient's line,
    its bar filling in foil gold to its share. rows = [(label, amount_text, share 0..1), ...]; a share of 0 prints an empty
    line (the athletes)."""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 200 * k))
    pw, ph = 1240, 250 + 96 * len(rows) + (70 if note else 0)
    sh = paper(pw, ph, seed=11); d = ImageDraw.Draw(sh)
    d.text((70, 52), header, font=M(24, 520), fill=A(MUTE, 255))
    d.text((70, 100), total_label, font=S(44), fill=A(INK, 255))
    q0 = ease((t - 0.2) / 0.6)
    d.text((pw - 70, 92), total, font=S(64), fill=A(INK, 255 * q0), anchor="ra")
    d.line([70, 182, pw - 70, 182], fill=A(INK, 200), width=2)
    for j, (lab, amt, share) in enumerate(rows):
        y = 214 + 96 * j; q = ease((t - 0.7 - j * 0.38) / 0.55)
        d.text((70, y), lab, font=M(30, 500), fill=A(INK, 255 * q))
        d.text((pw - 70, y - 4), amt, font=S(40), fill=A(INK if share else MUTE, 255 * q), anchor="ra")
        bx, by, bw = 70, y + 50, pw - 140
        d.line([bx, by + 8, bx + bw, by + 8], fill=A(MUTE, 70 * q), width=1)
        fill = bw * max(0.0, min(1.0, share)) * ease((t - 0.9 - j * 0.38) / 0.8)
        if fill > 1: d.rectangle([bx, by, bx + fill, by + 16], fill=A(AUDIT, 235))
        elif q > 0.5: d.text((bx, by - 6), "0", font=M(22, 500), fill=A(MUTE, 200 * q))
    if note:
        qn = ease((t - 1.0 - len(rows) * 0.38) / 0.5)
        d.text((70, ph - 82), note, font=S(38, italic=True), fill=A(INK, 255 * qn))
    sheet_on(im, sh, W // 2, H // 2 + 10, t, dur, rot=-0.8)
    return im

K.KINDS.update(flow=flow)

if __name__ == "__main__":
    out = "/tmp/claude-0/s/851109951036/scratchpad/lolo/style"; os.makedirs(out, exist_ok=True)
    bg = Image.open(sys.argv[1]).convert("RGB").resize((W, H)).convert("RGBA")
    tests = [("flow", 7.0, ("STATEMENT  /  OLYMPIC REVENUE  /  ONE CYCLE", "Where it went", "$7.6B", [("Organizing committees", "$X.XB", 0.42), ("National committees", "$X.XB", 0.20), ("Sport federations", "$X.XB", 0.15), ("IOC, Lausanne", "$X.XB", 0.10), ("Athletes, prize money", "$0", 0.0)], "The show runs on people it never pays.")),
             ("chapter", 3.0, (1, "The money")),
             ("number", 4.0, ("$7.75B", "one network, US TV rights", "through 2032")),
             ("quote", 5.0, ("Nobody forced you to run.", "the host", "forced")),
             ("iname", 4.0, ("Kirsty Coventry", "IOC President", "since June 2025")),
             ("split", 4.0, ("IOC revenue, one cycle", "$7.6B", "IOC prize money to athletes", "$0", "Amateur. On purpose.")),
             ("title", 4.0, ("THE BUSINESS", "Why pay what you already get free?"))]
    for i, (kk, dur, a) in enumerate(tests):
        fr = bg.copy(); fr.alpha_composite(K.KINDS[kk](dur * 0.8, dur, *a)); fr.convert("RGB").save(f"{out}/{i}_{kk}.jpg", quality=88)
    print("ok")

# ------------------------------------------------------------------ Lolo kinds: the results board and the cover flash
from lj_look import dot_text, AMBER, AMBER_OFF, GOLD as _GOLD, P as _P, Q as _Q, M as _M
_DOT = {}
def _dots(text, sz, lit, cols, pitch=7):
    k = (text, sz, lit, cols, pitch)
    if k not in _DOT: _DOT[k] = dot_text(text, _M(sz, 700), pitch=pitch, lit=lit, cols=cols)
    return _DOT[k]
def board(t, dur, header, rows, foot="", big=""):
    """stadium results board: rows = [(place, NAME, time, lit)]; rows light up one by one; `big` = the last line, larger"""
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("full", 215 * k))
    pw = 1160; x0 = (W - pw) // 2; L = blank(); d = ImageDraw.Draw(L)
    rh = _dots("0", 80, AMBER, 158).height + 14; bh = _dots("0", 116, AMBER, 158).height + 26 if big else 0
    ph = 110 + len(rows) * rh + bh + (100 if foot else 10)
    y0 = (H - ph) // 2
    d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=A((4, 4, 5), 238 * k))
    d.text((x0 + 40, y0 + 34), header, font=_M(26, 380), fill=A(STEEL, 235 * k))
    y = y0 + 96
    for j, r in enumerate(rows):
        p_, nm, tm = r[:3]; on = r[3] if len(r) > 3 else True
        lit = AMBER if (on and t > 0.35 + j * 0.28) else AMBER_OFF
        txt = f"{p_:>2} {nm:<8}{tm:>7}" if nm else " "
        dl = _dots(txt, 80, lit, 158); dl = dl.copy(); dl.putalpha(dl.getchannel("A").point(lambda v: int(v * k)))
        L.alpha_composite(dl, (x0 + 22, y)); y += dl.height + 14
    if big:
        lit = AMBER if t > 0.45 + len(rows) * 0.28 else AMBER_OFF
        dl = _dots(big, 116, lit, 158).copy(); dl.putalpha(dl.getchannel("A").point(lambda v: int(v * k)))
        L.alpha_composite(dl, (x0 + 22, y + 6)); y += dl.height + 20
    if foot: d.text((x0 + 40, y + 14), foot, font=_Q(46), fill=A(WHITE, 250 * k * ease((t - 0.9) / 0.5)))
    im.alpha_composite(L); return im
def cover(t, dur, top, bottom, sub=""):
    """magazine-cover headline: two Playfair lines rise in on the left, a camera flash pops, a gold hairline, an italic sub"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 230 * k))
    L = blank(); d = ImageDraw.Draw(L); x = 112
    for j, ln in enumerate((top, bottom)):
        if not ln: continue
        q = ease((t - 0.1 - j * 0.16) / 0.6); d.text((x, 300 + j * 156 + 18 * (1 - q)), ln, font=_P(150), fill=A(WHITE, 255 * k * q))
    rule(d, x + 6, 652, 600, (t - 0.45) / 0.7, 235 * k, col=_GOLD, width=2)
    if sub:
        for j, ln in enumerate(_wrap(sub, _Q(46), 1100)):
            d.text((x + 6, 676 + j * 58), ln, font=_Q(46), fill=A(_GOLD if j == 0 else WHITE, 245 * k * ease((t - 0.6) / 0.5)))
    im = finish(im, L)
    fl = max(0.0, 1 - abs(t - 0.32) / 0.22)   # one flash pop
    if fl > 0:
        F_ = Image.new("RGBA", (W, H), (255, 252, 244, int(150 * fl))); im.alpha_composite(F_)
    return im
K.KINDS.update(board=board, cover=cover)
