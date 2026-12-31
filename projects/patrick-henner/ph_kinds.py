"""Patrick Henner identity "THE INBOX" as animated overlay kinds (registers into modern.KINDS). See ph_look.py.
Same kind names/signatures as td_kinds.py so the build template reads the same, plus `email` and `doc` (paper sheets).
Smooth eases only. Red is a marker that wipes under words; black redaction bars hide what we don't show."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
from ph_look import N, M, RED, PAPER, STEEL, WHITE, INK, MUTE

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
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 185 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, H - 240; dx = 14 * (1 - ease(t / 0.7))
    rule(d, x, y - 16, 70, t / 0.6, 255 * k)
    d.text((x + dx, y), nm, font=N(72, 560), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    sub = "  /  ".join(v for v in (role, where) if v)
    if sub: d.text((x + dx * 1.5, y + 92), sub, font=M(26, 450), fill=A(STEEL, 235 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    """file-stamp top left: mono date line, then a serif label"""
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("top", 160 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 84; dx = 12 * (1 - ease(t / 0.6))
    n = int(len(text) * ease(t / 0.7))   # types on
    d.text((x + dx, y), text[:n], font=M(28, 500), fill=A(STEEL, 240 * k))
    if sub: d.text((x + dx, y + 42), sub, font=N(60, 560), fill=A(WHITE, 255 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)

def number(t, dur, value, label="", sub=""):
    """big serif numeral with a red marker wiping under it"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 118, 230
    f = N(300 if len(value) <= 4 else 220 if len(value) <= 7 else 150, 600)
    bb = d.textbbox((x, y0), value, font=f)
    marker(d, bb[0] - 14, bb[3] - 22, bb[2] + 14, bb[3] + 10, (t - 0.25) / 0.7, 235 * k)
    q = ease(t / 0.7); d.text((x, y0 + 14 * (1 - q)), value, font=f, fill=A(WHITE, 255 * k * q))
    yb = bb[3] + 30
    if label: d.text((x + 6, yb), label, font=N(52, 560), fill=A(WHITE, 255 * k * ease((t - 0.35) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, M(26, 450), 820)):
            d.text((x + 6, yb + 76 + j * 40), ln, font=M(26, 450), fill=A(STEEL, 230 * k * ease((t - 0.55) / 0.5)))
    return finish(im, L)

def quote(t, dur, text, who="", mark=None):
    """serif quote, centred, lines rise in; `mark` = a phrase in the quote that gets the red marker"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 228 * k))
    L = blank(); d = ImageDraw.Draw(L); f = N(78, 470); lines = _wrap(text, f, 1400); lh = 100
    y0 = (H - len(lines) * lh) // 2 - 40
    M_ = blank(); dm = ImageDraw.Draw(M_)
    for j, ln in enumerate(lines):
        s = ("“" if j == 0 else "") + ln + ("”" if j == len(lines) - 1 else "")
        q = ease((t - 0.1 - j * 0.14) / 0.6); yy = y0 + j * lh + 16 * (1 - q)
        if mark and mark.lower() in s.lower():
            w0 = f.getlength(s); i = s.lower().index(mark.lower())
            xs = W / 2 - w0 / 2 + f.getlength(s[:i]); xe = xs + f.getlength(s[i:i + len(mark)])
            marker(dm, xs - 8, yy + 52, xe + 8, yy + 92, (t - 0.8) / 0.7, 230 * k)
        d.text((W // 2, yy), s, font=f, fill=A(WHITE, 255 * k * q), anchor="ma")
    if who:
        yy = y0 + len(lines) * lh + 44; rule(d, W // 2 - 35, yy - 8, 70, (t - 0.4) / 0.5, 255 * k)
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
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 205 * k))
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
    """chapter card: mono 'File 0N', serif title, a red marker bar that wipes under the title"""
    im = blank(); k = inout(t, dur, 0.5, 0.6); im.alpha_composite(scrim("full", 245 * k))
    L = blank(); d = ImageDraw.Draw(L); q = ease(t / 0.8)
    d.text((W // 2, 400), f"File {int(num):02d}", font=M(32, 500), fill=A(STEEL, 255 * k * q), anchor="ma")
    f = N(120, 560); y = 470 + 10 * (1 - ease((t - 0.2) / 0.6)); tw = f.getlength(ttl)
    M_ = blank(); marker(ImageDraw.Draw(M_), W / 2 - tw / 2 - 16, y + 88, W / 2 + tw / 2 + 16, y + 140, (t - 0.45) / 0.7, 235 * k)
    im.alpha_composite(M_)
    d.text((W // 2, y), ttl, font=f, fill=A(WHITE, 255 * k * ease((t - 0.2) / 0.6)), anchor="ma")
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

K.KINDS.update(iname=iname, name=name, date=date, number=number, quote=quote, statement=statement, post=post, email=email,
               doc=doc, title=title, chapter=chapter, subs=subs, source=source, rec=rec)
K.source = source

if __name__ == "__main__":
    out = "/tmp/claude-0/s/851109951036/scratchpad/ph/style"; os.makedirs(out, exist_ok=True)
    bg = Image.open(sys.argv[1]).convert("RGB").resize((W, H)).convert("RGBA")
    tests = [("chapter", 3.0, (2, "The anonymous email")),
             ("email", 6.0, ("Anonymous", "UGA Athletics compliance", "Sexual Misconduct, UGA Distance and Track Head Coach", "June 23, 2023", ["Attached: 9 screenshots.", "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxxxxxx"], (1, 2))),
             ("quote", 5.0, ("This will never go public.", "Per The Athletic, 2025", "never go public")),
             ("iname", 4.0, ("Patrick Henner", "Former Georgia distance coach", "Coach of Hobbs Kessler")),
             ("statement", 6.0, ("University of Georgia", "Statement to The Athletic, December 2026", ["Once Mr. Henner resigned, UGA Athletics", "had no basis to publicly disclose", "unsubstantiated allegations or share them", "with student athletes."], (1, 2))),
             ("number", 3.5, ("0", "police records", "Records request came back empty")),
             ("date", 3.0, ("June 23, 2023  09:14", "The email lands"))]
    for i, (kk, dur, a) in enumerate(tests):
        fr = bg.copy(); fr.alpha_composite(K.KINDS[kk](dur * 0.75, dur, *a)); fr.convert("RGB").save(f"{out}/{i}_{kk}.jpg", quality=88)
    print("ok")
