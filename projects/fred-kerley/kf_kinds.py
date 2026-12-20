"""Fred Kerley identity "PHOTO FINISH vs COUNTDOWN" as animated overlay kinds (registers into modern.KINDS). See kf_look.py.
FINISH: a thin cyan finish line sweeps in, a time ruler with fine ticks, times set huge in Bricolage Grotesque.
COUNTDOWN: amber hairlines, the ban clock 2025 -> 2028 in IBM Plex Mono.
Other people's words: Fraunces Italic. Smooth eases only; no pills, boxes, stamps or highlighted numbers."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
from kf_look import B, Q, M, CYAN, AMBER, INK, ICE, MUTE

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
        elif kind == "left": m = np.clip((0.78 - x) / 0.78, 0, 1) ** 1.3 + 0 * y
        elif kind == "top": m = np.clip((0.42 - y) / 0.42, 0, 1) ** 1.6 + 0 * x
        else: m = 0.62 + 0.38 * np.clip(((x - .5) ** 2 + (y - .5) ** 2) / 0.5, 0, 1) + 0 * x * y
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
def hair(d, x, y, w, p, a, col=CYAN, width=2):
    lw = int(w * ease(p))
    if lw > 0: d.line([x, y, x + lw, y], fill=A(col, a), width=width)
def vline(d, x, y0, y1, p, a, col=CYAN, glow=True):
    ye = y0 + (y1 - y0) * ease(p)
    if ye <= y0 + 1: return
    if glow:
        for w_, ga in ((14, 26), (7, 55)): d.line((x, y0, x, ye), fill=A(col, ga * a / 255), width=w_)
    d.line((x, y0, x, ye), fill=A(col, a), width=2)

# ------------------------------------------------------------------ basic kinds
def iname(t, dur, nm, role="", where=""):
    """lower third: Bricolage name, cyan hairline, mono role line"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, H - 236; dx = 14 * (1 - ease(t / 0.7))
    hair(d, x, y - 18, 90, t / 0.6, 230 * k)
    d.text((x + dx, y), nm, font=B(76, 760, 82), fill=A(ICE, 255 * k * ease(t / 0.5)))
    sub = "  ·  ".join(v for v in (role, where) if v)
    if sub: d.text((x + dx * 1.5, y + 96), sub, font=M(26), fill=A(MUTE, 240 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    """mono date types on top left, Bricolage label under it, amber hairline"""
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("top", 205 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 120, 86
    n = int(len(text) * ease(t / 0.7))
    d.text((x, y), text[:n], font=M(30, True), fill=A(AMBER, 245 * k))
    hair(d, x, y + 48, 120, (t - 0.2) / 0.6, 200 * k, col=AMBER, width=1)
    if sub: d.text((x, y + 64 + 8 * (1 - ease((t - 0.25) / 0.5))), sub, font=B(60, 700, 82), fill=A(ICE, 255 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)

def number(t, dur, value, label="", sub="", tone="cyan"):
    """huge condensed numeral that rolls up digit by digit, a finish hairline under it"""
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 235 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 118, 210
    f = B(320 if len(value) <= 5 else 230 if len(value) <= 8 else 160, 800, 76)
    col = AMBER if tone == "amber" else CYAN
    # roll: each digit settles in sequence
    xx = x
    for i, ch in enumerate(value):
        p = ease((t - 0.05 - i * 0.07) / 0.45)
        if ch.isdigit() and p < 1:
            shown = str((int(ch) + int((1 - p) * 9)) % 10)
        else: shown = ch
        d.text((xx, y0 + 26 * (1 - p)), shown, font=f, fill=A(ICE, 255 * k * min(1, p * 1.6)))
        xx += f.getlength(ch)
    bb = d.textbbox((x, y0), value, font=f)
    hair(d, bb[0], bb[3] + 22, bb[2] - bb[0], (t - 0.35) / 0.7, 240 * k, col=col, width=3)
    yb = bb[3] + 40
    if label: d.text((x + 4, yb), label, font=B(56, 700, 84), fill=A(ICE, 255 * k * ease((t - 0.4) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, M(26), 820)):
            d.text((x + 6, yb + 80 + j * 40), ln, font=M(26), fill=A(MUTE, 235 * k * ease((t - 0.6) / 0.5)))
    return finish(im, L)

def quote(t, dur, text, who="", mark=None):
    """Fraunces Italic quote, left-aligned on a cyan vertical bar that grows; `mark` underlined in cyan"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 232 * k))
    L = blank(); d = ImageDraw.Draw(L); f = Q(76); lines = _wrap(text, f, 1300); lh = 102
    x = 260; y0 = (H - len(lines) * lh) // 2 - 30
    vline(d, x - 54, y0 + 6, y0 + len(lines) * lh - 10, t / 0.7, 240 * k, glow=False)
    for j, ln in enumerate(lines):
        q = ease((t - 0.1 - j * 0.14) / 0.6); yy = y0 + j * lh + 16 * (1 - q)
        if mark and mark.lower() in ln.lower():
            i = ln.lower().index(mark.lower()); xs = x + f.getlength(ln[:i]); xe = xs + f.getlength(ln[i:i + len(mark)])
            hair(d, xs, yy + 92, xe - xs, (t - 0.8) / 0.7, 240 * k, width=3)
        d.text((x, yy), ln, font=f, fill=A(ICE, 255 * k * q))
    if who: d.text((x, y0 + len(lines) * lh + 30), who, font=M(26), fill=A(MUTE, 240 * k * ease((t - 0.5) / 0.5)))
    return finish(im, L)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); f = B(92, 760, 80); lines = _wrap(headline, f, 1500); lh = 100
    x, y0 = 120, H - 150 - len(lines) * lh
    if kicker: d.text((x + 2, y0 - 50), kicker, font=M(26), fill=A(CYAN, 240 * k * ease(t / 0.5)))
    for j, ln in enumerate(lines):
        q = ease((t - 0.15 - j * 0.12) / 0.55); d.text((x, y0 + j * lh + 12 * (1 - q)), ln, font=f, fill=A(ICE, 255 * k * q))
    return finish(im, L)

def chapter(t, dur, num, ttl):
    """chapter card: the finish line drops through the frame, mono lap counter, Bricolage title"""
    im = blank(); k = inout(t, dur, 0.45, 0.6); im.alpha_composite(scrim("full", 246 * k))
    L = blank(); d = ImageDraw.Draw(L)
    vline(d, 300, 0, H, t / 0.6, 230 * k)
    d.text((360, 412), f"Part {int(num)}", font=M(30), fill=A(CYAN, 255 * k * ease((t - 0.15) / 0.5)))
    f = B(132, 780, 80); q = ease((t - 0.25) / 0.6)
    d.text((356 + 24 * (1 - q), 462), ttl, font=f, fill=A(ICE, 255 * k * q))
    return finish(im, L)

def subs(t, dur, words, size=40, y=966):
    im = blank()
    if not words: return im
    f = B(size + 6, 560, 92); groups, cur = [], []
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
    d.text((W - 44, H - 46), text, font=M(18), fill=A(ICE, 170 * k), anchor="ra")
    return im
def rec(t, dur, *a): return blank()

# ------------------------------------------------------------------ identity kinds
def photofinish(t, dur, header, marks, t0=9.80, t1=10.10, note=""):
    """photo-finish ruler along the bottom third; each mark = (label, time, col) gets its own finish line
    sweeping in from the left, with the time set huge above the first one"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 238 * k))
    L = blank(); d = ImageDraw.Draw(L); x0, x1, y = 140, W - 140, H - 170
    X = lambda v: x0 + (x1 - x0) * (v - t0) / (t1 - t0)
    hair(d, x0, y, x1 - x0, t / 0.6, 140 * k, col=ICE, width=1)
    n = int(round((t1 - t0) / 0.01))
    for i in range(n + 1):
        p = ease((t - 0.1 - i * 0.008) / 0.3)
        if p <= 0: continue
        xx = x0 + (x1 - x0) * i / n; big = i % 5 == 0
        d.line((xx, y - (18 if big else 8) * p, xx, y), fill=A(ICE, (200 if big else 100) * k), width=1)
        if big: d.text((xx, y + 14), f"{t0 + i * 0.01:.2f}", font=M(20), fill=A(MUTE, 230 * k * p), anchor="ma")
    d.text((x0, 112), header, font=M(28), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    for j, mk in enumerate(marks):
        lab, tv = mk[0], mk[1]; col = mk[2] if len(mk) > 2 else CYAN
        st = 0.6 + j * 0.9; p = (t - st) / 0.8
        if p <= 0: continue
        xm = x0 + (X(tv) - x0) * ease(p)
        vline(d, xm, y - 520, y + 4, 1.0, 245 * k, col=col)
        q = ease((t - st - 0.5) / 0.5)
        tf = B(140, 800, 76)
        ty = y - 470
        ax = "ra" if j % 2 == 0 else "la"
        tx = xm - 26 if ax == "ra" else xm + 26
        d.text((tx, ty), f"{tv:.2f}", font=tf, fill=A(ICE, 255 * k * q), anchor=ax)
        d.text((tx, ty + 160), lab, font=M(26, True), fill=A(col, 245 * k * q), anchor=ax)
    if note: d.text((x0, y - 600), note, font=B(44, 600, 90), fill=A(ICE, 235 * k * ease((t - 1.2) / 0.6)))
    return finish(im, L)

def banclock(t, dur, header, marks, big="", sub=""):
    """the ban clock: amber timeline 2025 -> 2028.6, markers light up one after another, a big mono date above"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 236 * k))
    L = blank(); d = ImageDraw.Draw(L); x0, x1, y = 180, W - 180, 700; y0v, y1v = 2025.0, 2028.6
    X = lambda v: x0 + (x1 - x0) * (v - y0v) / (y1v - y0v)
    d.text((x0, 150), header, font=M(28), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    if big:
        q = ease((t - 0.2) / 0.6); d.text((x0, 196 + 14 * (1 - q)), big, font=B(150, 800, 76), fill=A(ICE, 255 * k * q))
    if sub: d.text((x0 + 4, 380), sub, font=M(28, True), fill=A(AMBER, 245 * k * ease((t - 0.5) / 0.5)))
    hair(d, x0, y, x1 - x0, (t - 0.2) / 0.9, 120 * k, col=ICE, width=2)
    for yr in range(2025, 2029):
        p = ease((t - 0.3 - (yr - 2025) * 0.12) / 0.4)
        d.line((X(yr), y - 12, X(yr), y + 12), fill=A(ICE, 150 * k * p), width=1)
        d.text((X(yr), y + 24), str(yr), font=M(24), fill=A(MUTE, 235 * k * p), anchor="ma")
    for j, (v, lab, *o) in enumerate(marks):
        col = AMBER if (o and o[0] == "amber") else CYAN
        st = 0.9 + j * 0.55; p = ease((t - st) / 0.45)
        if p <= 0: continue
        xm = X(v); up = j % 2 == 0; r = 8 * p
        d.ellipse((xm - r, y - r, xm + r, y + r), fill=A(col, 255 * k))
        ty = y - 110 if up else y + 80
        d.line((xm, y - 10 if up else y + 10, xm, ty + (40 if up else 0)), fill=A(col, 170 * k * p), width=1)
        d.text((xm, ty), lab, font=M(24, True), fill=A(col, 250 * k * p), anchor="ma")
    # progress fill from suspension to now
    return finish(im, L)

def rivals(t, dur, header, rows, foot=""):
    """the field: rows of (name, best/result, status, tone). Bricolage names, mono notes; amber = hurt/out"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("left", 246 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0, rh = 140, 210, 150
    d.text((x, 130), header, font=M(28), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    for i, (nm, val, status, *tone) in enumerate(rows):
        st = 0.3 + i * 0.35; q = ease((t - st) / 0.5); y = y0 + i * rh
        col = AMBER if (tone and tone[0] == "amber") else CYAN
        hair(d, x, y + rh - 22, 1080, (t - st) / 0.7, 70 * k, col=ICE, width=1)
        d.text((x + 20 * (1 - q), y), nm, font=B(68, 760, 82), fill=A(ICE, 255 * k * q))
        if val: d.text((x + 760, y + 6), val, font=B(64, 800, 76), fill=A(ICE, 240 * k * q), anchor="la")
        d.text((x + 4, y + 82), status, font=M(26, True), fill=A(col, 245 * k * ease((t - st - 0.25) / 0.5)))
    if foot: d.text((x, y0 + len(rows) * rh + 20), foot, font=B(46, 620, 90), fill=A(ICE, 235 * k * ease((t - 0.6 - len(rows) * 0.35) / 0.6)))
    return finish(im, L)

def versus(t, dur, la, va, lb, vb, sub=""):
    """two times side by side on two finish lines (e.g. Bolt's opener vs Kerley's)"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 238 * k))
    L = blank(); d = ImageDraw.Draw(L)
    for j, (lab, v) in enumerate(((la, va), (lb, vb))):
        cx = 560 + j * 800; st = 0.2 + j * 0.6; q = ease((t - st) / 0.6)
        vline(d, cx - 300, 260, 820, (t - st) / 0.6, 230 * k)
        d.text((cx - 250, 360 + 16 * (1 - q)), v, font=B(230, 800, 76), fill=A(ICE, 255 * k * q))
        d.text((cx - 246, 640), lab, font=M(28, True), fill=A(CYAN, 245 * k * ease((t - st - 0.3) / 0.5)))
    if sub: d.text((W // 2, 900), sub, font=B(50, 640, 90), fill=A(ICE, 240 * k * ease((t - 1.4) / 0.6)), anchor="ma")
    return finish(im, L)

def tally(t, dur, header, items, foot=""):
    """a year strip: items = (year, label) light up left to right like splits on a clock (every team since 2017)"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("full", 236 * k))
    L = blank(); d = ImageDraw.Draw(L); n = len(items); x0, x1, y = 160, W - 160, 520
    d.text((x0, 220), header, font=M(28), fill=A(MUTE, 240 * k * ease(t / 0.5)))
    step = (x1 - x0) / max(1, n)
    for i, (yr, lab) in enumerate(items):
        st = 0.3 + i * 0.22; q = ease((t - st) / 0.45); cx = x0 + step * (i + 0.5)
        vline(d, cx - step / 2 + 8, y - 120, y + 140, (t - st) / 0.4, 200 * k, glow=False)
        d.text((cx - step / 2 + 30, y - 110), yr, font=B(84, 800, 76), fill=A(ICE, 255 * k * q))
        d.text((cx - step / 2 + 32, y + 4), lab, font=M(24, True), fill=A(CYAN, 245 * k * q))
    if foot: d.text((x0, y + 220), foot, font=B(56, 700, 84), fill=A(ICE, 245 * k * ease((t - 0.6 - n * 0.22) / 0.6)))
    return finish(im, L)

K.KINDS.update(iname=iname, name=name, date=date, number=number, quote=quote, title=title, chapter=chapter, subs=subs,
               rec=rec, photofinish=photofinish, banclock=banclock, rivals=rivals, versus=versus, tally=tally)
K.source = source

if __name__ == "__main__":   # preview sheet
    from kf_look import cover, grade
    bg = grade(cover(Image.open("/tmp/claude-0/s/851109951036/scratchpad/kerley/fr/doc_16.jpg"))).convert("RGBA")
    out = "/tmp/claude-0/s/851109951036/scratchpad/kerley/sf/kinds"; os.makedirs(out, exist_ok=True)
    T = [("photofinish", ("Enhanced Games · Las Vegas · May 24, 2026 · 100m", [("Prelims", 9.93), ("Final", 9.97, AMBER)])),
         ("banclock", ("The ban clock", [(2025.62, "Suspended", "amber"), (2026.4, "9.93 in Vegas"), (2027.61, "Free", "amber"), (2028.5, "LA trials")], "Aug 11, 2027", "Three missed tests. Two years.")),
         ("rivals", ("Who's healthy?", [("Noah Lyles", "9.79", "pulled up in the 200 final, season over", "amber"), ("Kishane Thompson", "", "no outdoor 100 all year", "amber"), ("Kenny Bednarek", "", "silver, silver"), ("Oblique Seville", "", "world champion, up and down")], "")),
         ("versus", ("Usain Bolt · 2009 opener", "9.93", "Fred Kerley · 2026 opener", "9.93", "Same opener. Bolt ran 9.58 that August.")),
         ("tally", ("Every US team, 2017 to 2024", [("2017", "400m"), ("2019", "400m · bronze"), ("2021", "100m · silver"), ("2022", "100m · gold"), ("2023", "100m"), ("2024", "100m · bronze")], "Never missed one.")),
         ("number", ("$250,000", "for one meet", "Enhanced Games prize money")), ("quote", ("I'm him. Who gonna stop me besides myself?", "Fred Kerley · Enhanced Games documentary", "I'm him.")),
         ("chapter", (2, "The ban")), ("iname", ("Noah Lyles", "US champion, 9.79", "CITIUS MAG")), ("date", ("May 24, 2026", "Las Vegas"))]
    ims = []
    for kk, a in T:
        dur = 6.0; fr = bg.copy(); fr.alpha_composite(K.KINDS[kk](dur * 0.75, dur, *a)); p = f"{out}/{kk}.jpg"; fr.convert("RGB").save(p, quality=85); ims.append(fr.convert("RGB").resize((640, 360)))
    s = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)))
    for i, x in enumerate(ims): s.paste(x, ((i % 2) * 640, (i // 2) * 360))
    s.save(f"{out}/sheet.jpg", quality=85); print("ok")
