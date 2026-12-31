"""Usain Bolt / SSL identity, "The Account Statement" (style frames 9 Dec 2026).
The money is the evidence: a bank-statement world. Security-paper guilloche lines, Martian Mono figures that roll like a
ledger, Fraunces heads, Instrument Serif italic quotes with the hardest words in debit red.
Palette: ledger green #0D241D, paper #EFE8D6, debit red #C2362B, aged gold #B8995A, steel #7F8C86.
No pills, no glass boxes, smooth eases only. Import after modern: registers into modern.KINDS and replaces modern.source."""
import math, random, sys
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import modern as K

W, H = 1920, 1080
GREEN, PAPER, RED, GOLD, STEEL, INK = (13, 36, 29), (239, 232, 214), (194, 54, 43), (184, 153, 90), (127, 140, 134), (20, 22, 20)
FD = "/home/user/YouTube-/tools/fonts/"
_fc = {}
def _f(n, s, wght=None):
    k = (n, int(s), wght)
    if k not in _fc:
        f = ImageFont.truetype(FD + n, int(s))
        if wght:
            try: f.set_variation_by_axes([wght, 106])
            except Exception: pass
        _fc[k] = f
    return _fc[k]
def head(s): return _f("Fraunces-SemiBold.ttf", s)
def ital(s): return _f("InstrumentSerif-Italic.ttf", s)
def mono(s, w=420): return _f("MartianMono[wdth,wght].ttf", s, w)

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.45, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return c + (int(max(0, min(255, a))),)

_SH = {}
def _shade(box, blur, alpha, col=INK):
    key = (box, blur)
    if key not in _SH:
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle(box, fill=255); _SH[key] = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", (W, H), col + (0,)); im.putalpha(_SH[key].point(lambda v: int(v * alpha))); return im
def _scrim(a, col=GREEN): return Image.new("RGBA", (W, H), col + (int(a),))

_GL = {}
def guilloche(w, h, col, alpha=38, n=26, phase=0.0):
    key = (w, h, col, alpha, n, round(phase, 2))
    if key not in _GL:
        L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        for k in range(n):
            pts = [(i, h * (k + .5) / n + 14 * math.sin(i / 37 + k * .7 + phase) + 9 * math.sin(i / 11.3 + k)) for i in range(0, w + 8, 8)]
            d.line(pts, fill=col + (alpha,), width=1)
        _GL[key] = L
    return _GL[key]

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
    rnd = random.Random(int(t * 24) * 31 + seed); out = []; n = sum(c.isdigit() for c in text); i = 0
    for c in text:
        if c.isdigit():
            done = t >= settle * (0.4 + 0.6 * i / max(1, n - 1)); i += 1; out.append(c if done else str(rnd.randint(0, 9)))
        else: out.append(c)
    return "".join(out)

def _money(v): return f"{v:,.2f}"

# ---------------------------------------------------------------- chapter: a statement page header
def chapter(t, dur, num, ttl, sub="", total="06"):
    k = inout(t, dur, 0.55, 0.6); im = _scrim(215 * k)
    g = guilloche(W, H, GOLD, int(26 * k), 30, t * 0.25); im.alpha_composite(g); d = ImageDraw.Draw(im)
    x0 = 150; a1 = 255 * k * ease((t - 0.12) / 0.5)
    _tracked(d, (x0, 380), f"STATEMENT {num} / {total}", mono(24, 600), A(GOLD, a1), 0.08)
    d.line((x0, 428, x0 + (W - 2 * x0) * ease((t - 0.1) / 0.9), 428), fill=A(PAPER, 160 * k), width=1)
    a2 = k * ease((t - 0.3) / 0.6)
    d.text((x0 - 4 + 20 * (1 - a2), 452), ttl, font=head(140), fill=A(PAPER, 255 * a2))
    if sub: _tracked(d, (x0, 640), sub.upper(), mono(22), A(STEEL, 255 * k * ease((t - 0.6) / 0.5)), 0.05)
    d.line((x0, 700, x0 + (W - 2 * x0) * ease((t - 0.3) / 0.9), 700), fill=A(PAPER, 90 * k), width=1)
    return im

# ---------------------------------------------------------------- ledger: the statement card, rows typed in, last row in red
def ledger(t, dur, rows, gap="", note="Figures as reported by the Jamaica Gleaner"):
    """rows: [(date, label, amount_float, red?)]; gap: big red figure under the rows."""
    k = inout(t, dur, 0.55, 0.55); im = _scrim(110 * k, INK); cw, ch = 900, 640; cx = 140; cy = 220 + 30 * (1 - ease(t / 0.7))
    im.alpha_composite(_shade((cx, int(cy) + 20, cx + cw, int(cy) + ch + 30), 40, 0.75 * k))
    card = Image.new("RGBA", (cw, ch), PAPER + (255,)); card.alpha_composite(guilloche(cw, ch, (40, 90, 70), 28, 40))
    c = ImageDraw.Draw(card)
    c.text((48, 40), "STOCKS & SECURITIES LTD", font=mono(22, 640), fill=GREEN)
    c.text((48, 76), "CLIENT ACCOUNT STATEMENT  ·  WELLJEN LTD", font=mono(17), fill=STEEL)
    c.line((48, 118, cw - 48, 118), fill=GREEN, width=2)
    y = 156
    for i, (dt, lab, amt, red) in enumerate(rows):
        a = ease((t - 0.45 - i * 0.55) / 0.35)
        if a <= 0: break
        col = RED if red else INK
        c.text((48, y), dt, font=mono(18, 520), fill=A(STEEL, 255 * a)); c.text((270, y), lab, font=mono(17, 520), fill=A(INK, 255 * a))
        f = mono(28 if red else 23, 720 if red else 520); txt = "US$ " + _roll(_money(amt), t - 0.45 - i * 0.55, 0.7, i)
        tw = c.textlength("US$ " + _money(amt), font=f); c.text((cw - 48 - tw, y - 4), txt, font=f, fill=A(col, 255 * a))
        y += 78; c.line((48, y - 22, cw - 48, y - 22), fill=(200, 192, 172, int(255 * a)), width=1)
    if gap:
        a = ease((t - 0.6 - len(rows) * 0.55) / 0.5)
        c.text((48, y + 8), "missing", font=ital(54), fill=A(RED, 255 * a))
        c.text((48, y + 70), gap, font=head(88), fill=A(RED, 255 * a))
    c.text((48, ch - 46), note, font=mono(14), fill=STEEL)
    card = card.rotate(-1.2, resample=Image.BICUBIC, expand=True)
    m = card.split()[3].point(lambda v: int(v * k)); card.putalpha(m)
    im.alpha_composite(card, (cx - 8, int(cy) - 10)); return im

# ---------------------------------------------------------------- number: a figure that rolls in
def number(t, dur, value, label, sub="", pos="l", red=False):
    k = inout(t, dur, 0.4, 0.45); im = blank()
    im.alpha_composite(_shade((0, 560, 1250, H) if pos == "l" else (W - 1250, 560, W, H), 120, 0.82 * k))
    d = ImageDraw.Draw(im); f = mono(150, 640); txt = _roll(value, t)
    tw = d.textlength(value, font=f); x = 120 if pos == "l" else W - 120 - tw
    d.line((x + 4, 712, x + 4 + 140 * ease(t / 0.6), 712), fill=A(GOLD, 255 * k), width=2)
    d.text((x, 728 + 12 * (1 - ease(t / 0.6))), txt, font=f, fill=A(RED if red else PAPER, 255 * k))
    a = 255 * k * ease((t - 0.45) / 0.45)
    _tracked(d, (x + 6, 930), label.upper(), mono(22, 600), A(GOLD, a), 0.05)
    if sub: _tracked(d, (x + 6, 966), sub.upper(), mono(18), A(STEEL, a), 0.05)
    return im

# ---------------------------------------------------------------- quote: Instrument Serif italic, hot tail in red
def quote(t, dur, text, who="", hot="", kicker="IN HIS OWN WORDS"):
    k = inout(t, dur, 0.5, 0.5); im = _scrim(200 * k); im.alpha_composite(guilloche(W, H, GOLD, int(20 * k), 26)); d = ImageDraw.Draw(im)
    f = ital(96 if len(text) < 70 else (80 if len(text) < 120 else 66)); lh = f.size * 1.12
    full = "“" + text + "”"; cut = len(full) - len(hot) - 1 if hot and text.endswith(hot) else len(full)
    cold_w = full[:cut].split(); lines = _wrap(d, full, f, 1420)
    y0 = H / 2 - len(lines) * lh / 2; x = 230
    _tracked(d, (x + 2, y0 - 80), kicker, mono(21, 600), A(GOLD, 230 * k), 0.08)
    d.line((x + 2, y0 - 36, x + 2 + 120 * ease((t - 0.05) / 0.6), y0 - 36), fill=A(RED, 255 * k), width=3)
    nw = 0
    for i, ln in enumerate(lines):
        a = k * ease((t - 0.25 - i * 0.18) / 0.55); xx = x + 16 * (1 - a)
        for w_ in ln.split():
            col = PAPER if nw < len(cold_w) else RED; nw += 1
            d.text((xx, y0 + i * lh), w_, font=f, fill=A(col, 255 * a)); xx += d.textlength(w_ + " ", font=f)
    if who:
        a = k * ease((t - 0.45 - len(lines) * 0.18) / 0.5)
        _tracked(d, (x + 4, y0 + len(lines) * lh + 34), who.upper(), mono(21, 520), A(PAPER, 235 * a), 0.05)
    return im

# ---------------------------------------------------------------- name tag (soundbite speakers): an account-holder line
def iname(t, dur, nm, role="", where=""):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 760, 1150, H), 90, 0.78 * k))
    d = ImageDraw.Draw(im); x, y = 120, 836
    d.line((x, y - 22, x + 12 + 120 * ease(t / 0.6), y - 22), fill=A(GOLD, 255 * k), width=2)
    a = 255 * k * ease((t - 0.2) / 0.45)
    d.text((x + 12 * (1 - a / 255), y - 12), nm, font=head(66), fill=A(PAPER, a))
    l2 = "  ·  ".join(x_ for x_ in (role, where) if x_)
    _tracked(d, (x + 3, y + 78), l2.upper(), mono(19), A(STEEL, a * 0.95), 0.05)
    return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

# ---------------------------------------------------------------- date: a statement date stamp, top-left
def date(t, dur, text, sub=""):
    k = inout(t, dur, 0.4, 0.5); im = blank(); im.alpha_composite(_shade((0, 40, 1000, 250), 60, 0.72 * k)); d = ImageDraw.Draw(im)
    _tracked(d, (102, 86), "DATE", mono(16, 600), A(GOLD, 255 * k), 0.12)
    n = int(len(text) * ease(t / 0.9)); d.text((100, 110), text[:n], font=head(58), fill=A(PAPER, 255 * k))
    if sub: _tracked(d, (102, 186), sub.upper(), mono(19), A(STEEL, 240 * k * ease((t - 0.7) / 0.4)), 0.05)
    return im

# ---------------------------------------------------------------- title line (kicker + headline, bottom-left)
def title(t, dur, kicker, headline, red=False):
    k = inout(t, dur, 0.5, 0.5); im = blank(); im.alpha_composite(_shade((0, 640, 1500, H), 110, 0.82 * k)); d = ImageDraw.Draw(im)
    d.line((122, 790, 122 + 12 + 110 * ease(t / 0.6), 790), fill=A(GOLD, 255 * k), width=2)
    _tracked(d, (122, 806), kicker.upper(), mono(21, 600), A(GOLD, 255 * k), 0.06)
    sz = 84
    while d.textlength(headline, font=head(sz)) > 1650 and sz > 46: sz -= 4
    a = k * ease((t - 0.2) / 0.6)
    d.text((118 + 16 * (1 - a), 846), headline, font=head(sz), fill=A(RED if red else PAPER, 255 * a))
    return im

# ---------------------------------------------------------------- stamp-free "ruling" line: a strike through a figure
def strike(t, dur, value, label, sub=""):
    """A figure, then a red rule drawn through it (the 2016 suspension notice that got withdrawn)."""
    im = number(t, dur, value, label, sub); d = ImageDraw.Draw(im); k = inout(t, dur, 0.4, 0.45)
    f = mono(150, 640); tw = d.textlength(value, font=f); p = ease((t - 1.0) / 0.5)
    if p > 0: d.line((112, 818, 112 + (tw + 16) * p, 808), fill=A(RED, 255 * k), width=8)
    return im

# ---------------------------------------------------------------- soundbite subtitles
def subs(t, dur, words, size=44, y=944):
    im = blank()
    if not words: return im
    f = ital(size + 6); d = ImageDraw.Draw(im); groups, cur = [], []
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
        d.text((x, y), w_, font=f, fill=A(PAPER, 255 if t >= s - 0.05 else 120)); x += d.textlength(w_ + " ", font=f)
    return im

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); k = inout(t, dur, 0.3, 0.5)
    _tracked(d, (W - 44, H - 46), text, mono(14), A(PAPER, 170 * k), 0.03, "r")
    return im

K.KINDS.update(chapter=chapter, number=number, quote=quote, iname=iname, name=name, date=date, title=title, subs=subs, source=source,
               ledger=ledger, strike=strike)
K.source = source

if __name__ == "__main__":   # style check: python3 bolt_kinds.py OUTDIR BG.jpg
    import os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    R = [("MAR 2012", "INITIAL DEPOSIT", 6200000, 0), ("OCT 31, 2022", "STATEMENT BALANCE", 12700000, 0), ("JAN 11, 2023", "ACTUAL BALANCE", 12000, 1)]
    tests = [("chapter", 3, ("chapter", "02", "The Paper Said Growing", "Welljen Ltd · 2012 – 2022")),
             ("ledger", 5, ("ledger", R, "US$12,688,000")),
             ("number", 3, ("number", "4.5%", "first compensation payout", "August 2025")),
             ("strike", 3, ("strike", "2016", "FSC moves to suspend SSL's licence", "withdrawn August 2017")),
             ("quote", 5, ("quote", "I'm not broke, but it was for my future.", "Usain Bolt · January 27, 2023", "it was for my future.")),
             ("iname", 3, ("iname", "Linton Gordon", "Usain Bolt's lawyer", "TVJ")),
             ("date", 3, ("date", "December 27, 2025", "Three former SSL executives arrested")),
             ("title", 3, ("title", "Jean-Ann Panton · charged Feb 17, 2023", "Not convicted. Trial set for February 2027.")),
             ("subs", 3, ("subs", [("For", 0.0, 0.2), ("me,", 0.2, 0.5), ("it's", 0.6, 0.8), ("tough.", 0.8, 1.6)]))]
    for nm, dur, spec in tests:
        fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](dur * 0.7, dur, *spec[1:])); fr.alpha_composite(source(1, 3, "TVJ News · January 2023"))
        fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
