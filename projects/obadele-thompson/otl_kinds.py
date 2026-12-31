"""Obadele Thompson identity "TAILWIND & PLAQUE" as animated overlay kinds (registers into modern.KINDS). See otl_look.py.
TAILWIND: thin gold streaks sweep left -> right behind the type, ultramarine scrims.
PLAQUE: big Newsreader serif figures with gold hairline rules, Space Grotesk labels. Smooth eases only."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
from otl_look import S, N, GOLD, BRONZE, ULTRA, INK, ICE, MUTE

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
        elif kind == "left": m = np.clip((0.80 - x) / 0.80, 0, 1) ** 1.3 + 0 * y
        elif kind == "top": m = np.clip((0.42 - y) / 0.42, 0, 1) ** 1.6 + 0 * x
        else: m = 0.66 + 0.34 * np.clip(((x - .5) ** 2 + (y - .5) ** 2) / 0.5, 0, 1) + 0 * x * y
        _C[kind] = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    im = Image.new("RGBA", (W, H), ULTRA + (0,)); im.putalpha(_C[kind].point(lambda v: int(v * alpha / 255))); return im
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
def hair(d, x, y, w, p, a, col=GOLD, width=2):
    lw = int(w * ease(p))
    if lw > 0: d.line([x, y, x + lw, y], fill=A(col, a), width=width)
_R = np.random.RandomState(7); _ST = [(_R.uniform(0, 1), _R.uniform(0.05, 0.95), _R.uniform(120, 520), _R.uniform(0.6, 1.4)) for _ in range(26)]
def streaks(d, t, a, y0=0, y1=H, n=26):
    """the tailwind: thin gold streaks drifting left -> right"""
    for i, (ph, yy, ln, sp) in enumerate(_ST[:n]):
        x = ((ph + t * 0.22 * sp) % 1.3) * (W + 600) - 600; y = y0 + (y1 - y0) * yy
        for j in range(6):
            seg = ln * (1 - j / 6)
            d.line((x + ln - seg, y, x + ln, y), fill=A(GOLD, a * (0.10 + 0.05 * j)), width=1)

# ------------------------------------------------------------------ basic kinds
def iname(t, dur, nm, role="", where=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, H - 236; dx = 14 * (1 - ease(t / 0.7))
    hair(d, x, y - 18, 90, t / 0.6, 230 * k)
    d.text((x + dx, y), nm, font=N(84, 560, 72), fill=A(ICE, 255 * k * ease(t / 0.5)))
    sub = "  ·  ".join(v for v in (role, where) if v)
    if sub: d.text((x + dx * 1.5, y + 104), sub, font=S(28, 500), fill=A(MUTE, 240 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("top", 205 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 84
    n = int(len(text) * ease(t / 0.7))
    d.text((x, y), text[:n], font=S(32, 600), fill=A(GOLD, 245 * k))
    hair(d, x, y + 50, 120, (t - 0.2) / 0.6, 200 * k, width=1)
    if sub: d.text((x, y + 64 + 8 * (1 - ease((t - 0.25) / 0.5))), sub, font=N(66, 520, 60), fill=A(ICE, 255 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)

def number(t, dur, value, label="", sub="", tone="gold"):
    """plaque numeral: big serif figure rolls in digit by digit over tailwind streaks, gold rule under it"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 238 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 118, 190
    streaks(ImageDraw.Draw(im), t, 255 * k, 150, 700)
    f = N(330 if len(value) <= 5 else 240 if len(value) <= 8 else 170, 520, 72)
    col = BRONZE if tone == "bronze" else GOLD
    xx = x
    for i, ch in enumerate(value):
        p = ease((t - 0.05 - i * 0.07) / 0.45)
        shown = str((int(ch) + int((1 - p) * 9)) % 10) if ch.isdigit() and p < 1 else ch
        d.text((xx, y0 + 26 * (1 - p)), shown, font=f, fill=A(ICE, 255 * k * min(1, p * 1.6)))
        xx += f.getlength(ch)
    bb = d.textbbox((x, y0), value, font=f)
    hair(d, bb[0], bb[3] + 26, bb[2] - bb[0], (t - 0.35) / 0.7, 240 * k, col=col, width=3)
    yb = bb[3] + 46
    if label: d.text((x + 4, yb), label, font=S(54, 600), fill=A(ICE, 255 * k * ease((t - 0.4) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, S(28, 400), 860)):
            d.text((x + 6, yb + 78 + j * 40), ln, font=S(28, 400), fill=A(MUTE, 235 * k * ease((t - 0.6) / 0.5)))
    return finish(im, L)

def quote(t, dur, text, who="", mark=None):
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 236 * k))
    L = blank(); d = ImageDraw.Draw(L); f = N(74, 380, 36); lines = _wrap(text, f, 1320); lh = 100
    x = 250; y0 = (H - len(lines) * lh) // 2 - 30
    d.text((x - 120, y0 - 70), "\u201c", font=N(220, 400, 72), fill=A(GOLD, 230 * k * ease(t / 0.5)))
    for j, ln in enumerate(lines):
        q = ease((t - 0.1 - j * 0.14) / 0.6); yy = y0 + j * lh + 16 * (1 - q)
        if mark and mark.lower() in ln.lower():
            i = ln.lower().index(mark.lower()); xs = x + f.getlength(ln[:i]); xe = xs + f.getlength(ln[i:i + len(mark)])
            hair(d, xs, yy + 90, xe - xs, (t - 0.8) / 0.7, 240 * k, width=3)
        d.text((x, yy), ln, font=f, fill=A(ICE, 255 * k * q))
    if who: d.text((x, y0 + len(lines) * lh + 34), who, font=S(28, 500), fill=A(MUTE, 240 * k * ease((t - 0.5) / 0.5)))
    return finish(im, L)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 220 * k))
    L = blank(); d = ImageDraw.Draw(L); f = N(96, 540, 72); lines = _wrap(headline, f, 1520); lh = 104
    x, y0 = 120, H - 150 - len(lines) * lh
    if kicker: d.text((x + 2, y0 - 52), kicker, font=S(28, 600), fill=A(GOLD, 240 * k * ease(t / 0.5)))
    for j, ln in enumerate(lines):
        q = ease((t - 0.15 - j * 0.12) / 0.55); d.text((x, y0 + j * lh + 12 * (1 - q)), ln, font=f, fill=A(ICE, 255 * k * q))
    return finish(im, L)

def chapter(t, dur, num, ttl):
    """chapter card: tailwind streaks rush across, gold rule draws, part label, serif title"""
    im = blank(); k = inout(t, dur, 0.45, 0.6); im.alpha_composite(scrim("full", 248 * k))
    streaks(ImageDraw.Draw(im), t * 2.2, 255 * k)
    L = blank(); d = ImageDraw.Draw(L)
    d.text((300, 404), f"Part {int(num)}", font=S(32, 500), fill=A(GOLD, 255 * k * ease((t - 0.15) / 0.5)))
    hair(d, 300, 454, 220, t / 0.6, 230 * k)
    f = N(150, 540, 72); q = ease((t - 0.25) / 0.6)
    d.text((296 + 24 * (1 - q), 470), ttl, font=f, fill=A(ICE, 255 * k * q))
    return finish(im, L)

def subs(t, dur, words, size=40, y=966):
    im = blank()
    if not words: return im
    f = S(size + 4, 520); groups, cur = [], []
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
        d.text((x, y), w_, font=f, fill=A(ICE, 255 if t >= s - 0.05 else 120)); x += f.getlength(w_ + " ")
    return finish(im, L)

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 44, H - 46), text, font=S(19, 400), fill=A(ICE, 170 * k), anchor="ra")
    return im
def rec(t, dur, *a): return blank()

# ------------------------------------------------------------------ identity kinds
def alltime(t, dur, header, rows, hi=None, foot=""):
    """all-conditions list: rows (time, wind, name, year); the row whose name contains `hi` is set in gold"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 246 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0, rh = 140, 200, 96
    d.text((x, 120), header, font=S(30, 500), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    for i, (tm, wind, nm, yr) in enumerate(rows):
        st = 0.25 + i * 0.22; q = ease((t - st) / 0.5); y = y0 + i * rh
        g = hi and hi.lower() in nm.lower(); col = GOLD if g else ICE
        hair(d, x, y + rh - 14, 1060, (t - st) / 0.7, (150 if g else 60) * k, col=GOLD if g else ICE, width=1)
        d.text((x + 18 * (1 - q), y), tm, font=N(70, 560, 72), fill=A(col, 255 * k * q))
        d.text((x + 220, y + 24), wind, font=S(24, 400), fill=A(MUTE, 230 * k * q))
        d.text((x + 380, y + 12), nm, font=S(44, 600 if g else 500), fill=A(col, 250 * k * q))
        d.text((x + 960, y + 18), yr, font=S(32, 400), fill=A(MUTE, 230 * k * q))
    if foot: d.text((x, y0 + len(rows) * rh + 24), foot, font=N(50, 480, 60), fill=A(ICE, 240 * k * ease((t - 0.6 - len(rows) * 0.22) / 0.6)))
    return finish(im, L)

def span(t, dur, header, a, b, big, marks=(), sub=""):
    """the gap: a gold rule from year a to year b fills with tailwind, markers (year, label) light up, big serif count"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 240 * k))
    L = blank(); d = ImageDraw.Draw(L); x0, x1, y = 180, W - 180, 700
    X = lambda v: x0 + (x1 - x0) * (v - a) / (b - a)
    d.text((x0, 150), header, font=S(30, 500), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    q = ease((t - 0.2) / 0.6); d.text((x0, 190 + 14 * (1 - q)), big, font=N(190, 540, 72), fill=A(ICE, 255 * k * q))
    if sub: d.text((x0 + 6, 430), sub, font=S(32, 600), fill=A(GOLD, 245 * k * ease((t - 0.5) / 0.5)))
    d.line((x0, y, x1, y), fill=A(ICE, 70 * k), width=2)
    hair(d, x0, y, x1 - x0, (t - 0.4) / 1.6, 255 * k, width=4)
    for yr in range(int(a), int(b) + 1, 2 if b - a > 8 else 1):
        p = ease((t - 0.3 - (yr - a) * 0.06) / 0.4)
        d.line((X(yr), y - 10, X(yr), y + 10), fill=A(ICE, 140 * k * p), width=1)
        d.text((X(yr), y + 24), str(yr), font=S(24, 400), fill=A(MUTE, 235 * k * p), anchor="ma")
    for j, (v, lab) in enumerate(marks):
        st = 0.8 + j * 0.6; p = ease((t - st) / 0.45)
        if p <= 0: continue
        xm = X(v); r = 9 * p; up = j % 2 == 0
        d.ellipse((xm - r, y - r, xm + r, y + r), fill=A(GOLD, 255 * k))
        ty = y - 120 if up else y + 80
        d.line((xm, y - 12 if up else y + 12, xm, ty + (44 if up else 0)), fill=A(GOLD, 170 * k * p), width=1)
        d.text((xm, ty), lab, font=S(28, 600), fill=A(ICE, 250 * k * p), anchor="ma")
    return finish(im, L)

def versus(t, dur, la, va, lb, vb, sub=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 240 * k))
    streaks(ImageDraw.Draw(im), t, 200 * k, 250, 830)
    L = blank(); d = ImageDraw.Draw(L)
    for j, (lab, v) in enumerate(((la, va), (lb, vb))):
        cx = 540 + j * 820; st = 0.2 + j * 0.7; q = ease((t - st) / 0.6)
        d.text((cx - 300, 330 + 16 * (1 - q)), v, font=N(250, 540, 72), fill=A(ICE, 255 * k * q))
        hair(d, cx - 296, 640, 520, (t - st - 0.2) / 0.6, 240 * k, width=3)
        d.text((cx - 294, 664), lab, font=S(30, 600), fill=A(GOLD, 245 * k * ease((t - st - 0.3) / 0.5)))
    if sub: d.text((W // 2, 880), sub, font=N(54, 480, 60), fill=A(ICE, 240 * k * ease((t - 1.6) / 0.6)), anchor="ma")
    return finish(im, L)

def podium(t, dur, header, rows, foot=""):
    """the final: rows (place, name, time, tone); third place gets the bronze rule"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 246 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0, rh = 140, 230, 170
    d.text((x, 140), header, font=S(30, 500), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    for i, (pl, nm, tm, *tone) in enumerate(rows):
        st = 0.3 + i * 0.6; q = ease((t - st) / 0.5); y = y0 + i * rh
        col = BRONZE if (tone and tone[0] == "bronze") else ICE
        d.text((x, y), pl, font=S(34, 500), fill=A(MUTE, 240 * k * q))
        d.text((x + 120 + 20 * (1 - q), y - 20), nm, font=N(82, 560, 72), fill=A(col, 255 * k * q))
        d.text((x + 1060, y - 10), tm, font=N(74, 520, 72), fill=A(col, 245 * k * q))
        hair(d, x, y + 96, 1300, (t - st) / 0.7, (230 if col == BRONZE else 60) * k, col=col, width=3 if col == BRONZE else 1)
    if foot: d.text((x, y0 + len(rows) * rh + 10), foot, font=N(52, 480, 60), fill=A(GOLD, 240 * k * ease((t - 0.6 - len(rows) * 0.6) / 0.6)))
    return finish(im, L)

def tally(t, dur, header, items, foot=""):
    """a strip of items (big, label) lighting up left to right, gold rules between"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 238 * k))
    L = blank(); d = ImageDraw.Draw(L); n = len(items); x0, x1, y = 160, W - 160, 500
    d.text((x0, 220), header, font=S(30, 500), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    step = (x1 - x0) / max(1, n)
    for i, (big, lab) in enumerate(items):
        st = 0.3 + i * 0.25; q = ease((t - st) / 0.45); cx = x0 + step * i
        hair(d, cx + 10, y - 130, step - 60, (t - st) / 0.5, 220 * k, width=2)
        d.text((cx + 10, y - 110), big, font=N(110 if len(big) < 7 else 80, 540, 72), fill=A(ICE, 255 * k * q))
        for j, ln in enumerate(_wrap(lab, S(26, 500), step - 60)):
            d.text((cx + 14, y + 40 + j * 36), ln, font=S(26, 500), fill=A(GOLD, 245 * k * q))
    if foot: d.text((x0, y + 230), foot, font=N(58, 500, 60), fill=A(ICE, 245 * k * ease((t - 0.6 - n * 0.25) / 0.6)))
    return finish(im, L)

K.KINDS.update(iname=iname, name=name, date=date, number=number, quote=quote, title=title, chapter=chapter, subs=subs,
               rec=rec, alltime=alltime, span=span, versus=versus, podium=podium, tally=tally)
K.source = source

if __name__ == "__main__":
    from otl_look import cover, grade
    bg = grade(cover(Image.open(sys.argv[1]))).convert("RGBA")
    out = "/tmp/claude-0/s/851109951036/scratchpad/oba/sf"; os.makedirs(out, exist_ok=True)
    T = [("alltime", ("Fastest 100m ever run, any conditions", [("9.58", "+0.9", "Usain Bolt", "2009"), ("9.63", "+1.5", "Usain Bolt", "2012"), ("9.67", "+4.1", "Marcell Jacobs", "2026"), ("9.68", "+4.1", "Tyson Gay", "2008"), ("9.69", "+5.7", "Obadele Thompson", "1996"), ("9.69", "0.0", "Usain Bolt", "2008")], "Obadele", "Still tied for 5th. Thirty years later.")),
         ("span", ("Fastest 100m in any conditions", 1996, 2008, "12 years", [(1996.3, "Thompson 9.69"), (2008.5, "Gay 9.68")], "Nobody ran faster, wind or no wind.")),
         ("versus", ("Obadele Thompson · April 1996", "9.69", "Usain Bolt · August 2008", "9.69", "Same number. Twelve years apart.")),
         ("podium", ("Olympic final · 100m · 2000", [("1st", "Maurice Greene", "9.87"), ("2nd", "Ato Boldon", "9.99"), ("3rd", "Obadele Thompson", "10.04", "bronze")], "Barbados' first Olympic medal as a nation. Still its only one.")),
         ("tally", ("National records, still standing", [("9.87", "100m · 1998"), ("19.97", "200m · 2000"), ("20.26", "200m indoors · 1999")], "")),
         ("number", ("9.69", "seconds · wind +5.7", "UTEP Invitational · April 13, 1996")), ("quote", ("At the end of these 10 seconds, I wanted people to know what Barbados was, who we were.", "Obadele Thompson · CBC Barbados, 2025", "who we were")),
         ("chapter", (2, "Nine six-nine")), ("iname", ("Obadele Thompson", "Olympic bronze, 100m", "2000")), ("date", ("April 13, 1996", "His first outdoor race of the year"))]
    ims = []
    for kk, a in T:
        dur = 6.0; fr = bg.copy(); fr.alpha_composite(K.KINDS[kk](dur * 0.75, dur, *a)); p = f"{out}/{kk}.jpg"; fr.convert("RGB").save(p, quality=85); ims.append(fr.convert("RGB").resize((640, 360)))
    s = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)))
    for i, x in enumerate(ims): s.paste(x, ((i % 2) * 640, (i // 2) * 360))
    s.save(f"{out}/sheet.jpg", quality=85); print("ok")
