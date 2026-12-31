"""Tara Davis-Woodhall identity "THE BOARD" as animated overlay kinds (registers into modern.KINDS). See sb_look.py.
Two kinds of time: race-clock numerals (Bricolage, condensed, heavy) in TRACK red, and phone timestamps (Bricolage, small,
sentence case) in cold SCREEN blue-white. Quotes in Instrument Serif italic. Graphics sit on the footage over a soft black
scrim; no boxes, pills, glass panels or tracked caps. Smooth eases only (no slams)."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
from td_look import B, Q, TRACK, SCREEN, WHITE, INK, MUTE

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
def tick(d, x, y, w, p, a, col=TRACK):
    lw = int(w * ease(p))
    if lw > 0: d.line([x, y, x + lw, y], fill=A(col, a), width=4)

def ruler(d, x, y, w, p, a, col=None):
    """measuring tape: a hairline with ticks every 20 px (long every 100), drawn left to right"""
    col = col or SCREEN; lw = int(w * ease(p))
    if lw <= 0: return
    d.line([x, y, x + lw, y], fill=A(col, a * 0.8), width=2)
    for i in range(0, lw + 1, 20):
        h = 16 if i % 100 == 0 else 7
        d.line([x + i, y, x + i, y - h], fill=A(col, a * (0.9 if h > 10 else 0.55)), width=2)
# ------------------------------------------------------------------ kinds
def iname(t, dur, nm, role="", where=""):
    """lower third: name in Bricolage, a red tick above, role/where as a phone-style timestamp line"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 175 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, H - 230; dx = 14 * (1 - ease(t / 0.7))
    tick(d, x, y - 14, 90, t / 0.6, 255 * k)
    d.text((x + dx, y), nm, font=B(60, 750, 90), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    sub = "  ·  ".join(v for v in (role, where) if v)
    if sub: d.text((x + dx * 1.5, y + 76), sub, font=B(30, 500), fill=A(SCREEN, 235 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    """phone timestamp, top left: small date line, then a bigger label"""
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("top", 150 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 86; dx = 12 * (1 - ease(t / 0.6))
    d.text((x + dx, y), text, font=B(32, 550), fill=A(SCREEN, 240 * k * ease(t / 0.45)))
    if sub: d.text((x + dx, y + 44), sub, font=B(54, 750, 88), fill=A(WHITE, 255 * k * ease((t - 0.2) / 0.5)))
    return finish(im, L)

def number(t, dur, value, label="", sub=""):
    """race-clock numeral in track red; digits run like a timer before they settle (smooth, no slam)"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 210 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 118, 250
    f = B(300 if len(value) <= 5 else 210 if len(value) <= 8 else 150, 800, 75)
    p = ease(t / 1.0); shown = ""
    for i, c in enumerate(value):
        shown += str((int(t * 24) + i * 7) % 10) if (c.isdigit() and p < 1 and i >= int(p * len(value))) else c
    d.text((x, y0), shown, font=f, fill=A(TRACK, 255 * k))
    bb = d.textbbox((x, y0), value, font=f); ruler(d, x + 4, bb[3] + 18, bb[2] - bb[0], (t - 0.2) / 0.9, 255 * k); yb = bb[3] + 40
    if label: d.text((x + 6, yb), label, font=B(46, 700, 90), fill=A(WHITE, 255 * k * ease((t - 0.35) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, B(32, 450), 820)):
            d.text((x + 6, yb + 66 + j * 42), ln, font=B(32, 450), fill=A(SCREEN, 230 * k * ease((t - 0.55) / 0.5)))
    return finish(im, L)

def quote(t, dur, text, who="", tone=None):
    """serif quote, centred; lines rise in one after another"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 225 * k))
    L = blank(); d = ImageDraw.Draw(L); f = Q(74); lines = _wrap(text, f, 1380); lh = 92
    y0 = (H - len(lines) * lh) // 2 - 40
    for j, ln in enumerate(lines):
        s = ("“" if j == 0 else "") + ln + ("”" if j == len(lines) - 1 else "")
        q = ease((t - 0.1 - j * 0.14) / 0.6)
        d.text((W // 2, y0 + j * lh + 16 * (1 - q)), s, font=f, fill=A(WHITE, 255 * k * q), anchor="ma")
    if who:
        yy = y0 + len(lines) * lh + 40; tick(d, W // 2 - 40, yy - 8, 80, (t - 0.4) / 0.5, 255 * k)
        d.text((W // 2, yy + 14), who, font=B(30, 550), fill=A(SCREEN, 235 * k * ease((t - 0.5) / 0.5)), anchor="ma")
    return finish(im, L)

def statement(t, dur, who, when, lines, lit=()):
    """an official statement / message read out: serif lines, the lit ones white, the rest muted; red tick"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 235 * k)); im.alpha_composite(scrim("left", 120 * k))
    L = blank(); d = ImageDraw.Draw(L); x = 150; y = max(150, (H - (len(lines) * 90 + 200)) // 2)
    tick(d, x, y, 180, t / 0.6, 255 * k)
    d.text((x, y + 22), who, font=B(46, 750, 90), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    d.text((x, y + 80), when, font=B(30, 500), fill=A(SCREEN, 230 * k * ease((t - 0.15) / 0.5)))
    y += 160; step = max(0.18, min(0.5, (dur - 2.0) / max(1, len(lines))))
    for i, ln in enumerate(lines):
        q = ease((t - 0.4 - i * step) / 0.6)
        lit_now = i in lit and t > 0.4 + len(lines) * step * 0.6
        col = WHITE if (i in lit or not lit) else MUTE
        a = (255 if (i in lit or not lit) else 160) * k * q
        if i in lit and not lit_now: col, a = MUTE, 170 * k * q
        d.text((x, y + i * 90 + 12 * (1 - q)), ln, font=Q(70), fill=A(col, a))
    return finish(im, L)

def post(t, dur, top, bottom, caption=""):
    """phone-post stamp, lower left: '<app> · <date>' then a bigger label, optional serif line"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 200 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 600; dx = 14 * (1 - ease(t / 0.7))
    d.text((x + dx, y), top, font=B(32, 550), fill=A(SCREEN, 235 * k * ease(t / 0.5)))
    lines = _wrap(bottom, B(58, 750, 88), 700)
    for j, ln in enumerate(lines): d.text((x + dx, y + 44 + j * 66), ln, font=B(58, 750, 88), fill=A(WHITE, 255 * k * ease((t - 0.15) / 0.5)))
    if caption:
        for j, ln in enumerate(_wrap(caption, Q(62), 720)):
            d.text((x, y + 60 + len(lines) * 66 + 20 + j * 70), ln, font=Q(62), fill=A(WHITE, 255 * k * ease((t - 0.45) / 0.6)))
    return finish(im, L)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); f = B(80, 780, 85); lines = _wrap(headline, f, 1450); lh = 90
    x, y0 = 120, H - 150 - len(lines) * lh
    d.text((x + 2, y0 - 52), kicker, font=B(32, 550), fill=A(SCREEN, 235 * k * ease(t / 0.5)))
    for j, ln in enumerate(lines):
        q = ease((t - 0.15 - j * 0.12) / 0.55); d.text((x, y0 + j * lh + 12 * (1 - q)), ln, font=f, fill=A(WHITE, 255 * k * q))
    return finish(im, L)

def chapter(t, dur, num, ttl):
    """chapter card over dimmed footage: a split time like a lap readout ('PART 2' as '02'), title in serif"""
    im = blank(); k = inout(t, dur, 0.5, 0.6); im.alpha_composite(scrim("full", 240 * k))
    L = blank(); d = ImageDraw.Draw(L); q = ease(t / 0.8)
    d.text((W // 2, 330 + 10 * (1 - q)), f"{int(num):02d}", font=B(220, 800, 75), fill=A(TRACK, 255 * k * q), anchor="ma")
    ruler(d, W // 2 - 200, 616, 400, (t - 0.2) / 0.8, 255 * k, SCREEN)
    d.text((W // 2, 640 + 10 * (1 - ease((t - 0.3) / 0.6))), ttl, font=Q(84), fill=A(WHITE, 255 * k * ease((t - 0.3) / 0.6)), anchor="ma")
    return finish(im, L)

def subs(t, dur, words, size=40, y=966):
    im = blank()
    if not words: return im
    f = B(size, 600); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 50 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    im.alpha_composite(scrim("bottom", 125)); L = blank(); d = ImageDraw.Draw(L)
    txt = " ".join(x[0] for x in g); x = (W - f.getlength(txt)) / 2
    for w_, s, e in g:
        col = TRACK if w_.startswith("[") else WHITE
        d.text((x, y), w_, font=f, fill=A(col, 255 if t >= s - 0.05 else 125)); x += f.getlength(w_ + " ")
    return finish(im, L)

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 44, H - 46), text, font=B(20, 450), fill=A((228, 232, 240), 175 * k), anchor="ra")
    return im

def rec(t, dur, *a): return blank()

K.KINDS.update(iname=iname, name=name, date=date, number=number, quote=quote, statement=statement, post=post,
               title=title, chapter=chapter, subs=subs, source=source, rec=rec)
K.source = source

if __name__ == "__main__" and False:
    S = "/home/user/YouTube-/projects/sam-blaskowski/stills/"
    out = "/tmp/claude-0/s/851109951036/scratchpad/sb/kinds_test"; os.makedirs(out, exist_ok=True)
    bg = Image.open(S + "race.png").convert("RGB").resize((W, H)).convert("RGBA")
    tests = [("number", 3.0, ("9.89", "100 meters · wind +1.5", "Music City Track Carnival · May 30, 2026")),
             ("iname", 4.0, ("Sam Blaskowski", "Nike athlete", "Star Athletics")),
             ("date", 3.0, ("September 14, 2026", "The video goes up")),
             ("quote", 4.0, ("Imagine posting this.", "Sam's Snapchat story")),
             ("statement", 6.0, ("Star Athletics", "Statement · September 23, 2026", ["Star Athletics does not condone racism,", "discrimination or bullying of any kind…", "the appropriate next steps is to have", "Sam Blaskowski leave Star Athletics."], (2, 3))),
             ("post", 4.0, ("Snapchat · high school", "Posted September 14, 2026", "The N-word. Over and over.")),
             ("chapter", 3.0, (3, "The video")),
             ("subs", 3.0, ([("I", 0, .3), ("ran", .3, .6), ("it", .6, .8), ("[N-word]", .8, 1.4)],)),
             ("title", 3.0, ("Division 3 · La Crosse", "14 national titles"))]
    for i, (k, dur, a) in enumerate(tests):
        fr = bg.copy(); fr.alpha_composite(K.KINDS[k](dur * 0.7, dur, *a)); fr.convert("RGB").save(f"{out}/{i}_{k}.jpg", quality=85)
    print("ok")
