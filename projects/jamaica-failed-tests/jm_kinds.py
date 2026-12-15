"""Jamaica identity v2 "PRESS" as animated overlay kinds (registers into modern.KINDS). See jm_look.py.
Everything is drawn over the running footage: a neutral black scrim, white type in Schibsted Grotesk (sentence case),
quotes and excerpts in Newsreader, soft shadows, smooth eases (no slams, no colour accent, no boxes)."""
import sys, os, math
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
from jm_look import INK, WHITE, PAPER, GREY, DARK, G, S, grade, bw, fill, text_shadow

W, H = 1920, 1080
P = os.path.dirname(os.path.abspath(__file__))
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.5, b=0.45): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def A(c, a): return tuple(c[:3]) + (int(max(0, min(255, a))),)
_C = {}
def scrim(kind, alpha):
    """neutral black gradient (cached per kind, alpha applied by point())"""
    if kind not in _C:
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        if kind == "bottom": m = np.clip((y - 0.38) / 0.62, 0, 1) ** 1.6 + 0 * x
        elif kind == "left": m = np.clip((0.78 - x) / 0.78, 0, 1) ** 1.3 + 0 * y
        elif kind == "right": m = np.clip((x - 0.22) / 0.78, 0, 1) ** 1.3 + 0 * y
        elif kind == "top": m = np.clip((0.4 - y) / 0.4, 0, 1) ** 1.6 + 0 * x
        else: m = 0.55 + 0.45 * np.clip(((x - .5) ** 2 + (y - .5) ** 2) / 0.5, 0, 1) + 0 * x * y   # "full": vignette
        _C[kind] = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    im = Image.new("RGBA", (W, H), INK + (0,)); im.putalpha(_C[kind].point(lambda v: int(v * alpha / 255))); return im
def _wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) > maxw and cur: out.append(cur); cur = w_
        else: cur = s
    return out + [cur]
def finish(base, layer, sh=True):
    base.alpha_composite(text_shadow(layer) if sh else layer); return base
def bar(d, x, y, h, p, a):
    hh = int(h * ease(p))
    if hh > 0: d.rectangle([x, y, x + 3, y + hh], fill=A(WHITE, a))

# ------------------------------------------------------------------ standard kinds
def iname(t, dur, nm, role="", where=""):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 170 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 128, H - 236; dx = 16 * (1 - ease(t / 0.7))
    sub = "  ·  ".join(v for v in (role, where) if v)
    bar(d, x, y + 6, 112 if sub else 66, t / 0.6, 255 * k)
    d.text((x + 28 + dx, y), nm, font=G(58, 700), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    if sub: d.text((x + 30 + dx * 1.6, y + 74), sub, font=G(30, 400), fill=A(GREY, 255 * k * ease((t - 0.25) / 0.5)))
    return finish(im, L)
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    im = blank(); k = inout(t, dur, 0.45, 0.45); im.alpha_composite(scrim("top", 150 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y = 128, 92
    bar(d, x, y + 4, 86 if sub else 44, t / 0.5, 255 * k)
    d.text((x + 26 + 12 * (1 - ease(t / 0.6)), y - 2), text, font=G(40, 650), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    if sub: d.text((x + 27, y + 52), sub, font=G(28, 400), fill=A(GREY, 255 * k * ease((t - 0.3) / 0.5)))
    return finish(im, L)

def number(t, dur, value, label="", sub="", kicker=""):
    im = blank(); k = inout(t, dur, 0.5, 0.45); im.alpha_composite(scrim("left", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); x, y0 = 128, 300; f = G(230 if len(value) <= 6 else 160, 800)
    p = ease(t / 0.9); shown = ""
    for i, c in enumerate(value):
        shown += str((int(t * 20) + i * 3) % 10) if (c.isdigit() and p < 1 and i >= int(p * len(value))) else c
    if kicker: d.text((x + 6, y0 - 34), kicker, font=G(30, 500), fill=A(GREY, 255 * k))
    d.text((x, y0), shown, font=f, fill=A(WHITE, 255 * k))
    if label: d.text((x + 8, y0 + 270), label, font=G(44, 650), fill=A(WHITE, 255 * k * ease((t - 0.3) / 0.5)))
    if sub:
        for j, ln in enumerate(_wrap(sub, G(30, 400), 760)):
            d.text((x + 8, y0 + 334 + j * 40), ln, font=G(30, 400), fill=A(GREY, 255 * k * ease((t - 0.5) / 0.5)))
    return finish(im, L)

def quote(t, dur, text, who=""):
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 228 * k))
    L = blank(); d = ImageDraw.Draw(L); f = S(66, 400, 60); lines = _wrap(text, f, 1320); lh = 84
    y0 = (H - len(lines) * lh) // 2 - 40
    for j, ln in enumerate(lines):
        s = ("“" if j == 0 else "") + ln + ("”" if j == len(lines) - 1 else "")
        q = ease((t - 0.1 - j * 0.12) / 0.6)
        d.text((W // 2, y0 + j * lh + 14 * (1 - q)), s, font=f, fill=A(WHITE, 255 * k * q), anchor="ma")
    if who: d.text((W // 2, y0 + len(lines) * lh + 36), "—  " + who, font=G(28, 500), fill=A(GREY, 255 * k * ease((t - 0.5) / 0.5)), anchor="ma")
    return finish(im, L)

def title(t, dur, kicker, headline):
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim("bottom", 215 * k))
    L = blank(); d = ImageDraw.Draw(L); f = G(74, 700); lines = _wrap(headline, f, 1500); lh = 86
    x, y0 = 128, H - 150 - len(lines) * lh
    d.text((x + 2, y0 - 50), kicker, font=G(30, 500), fill=A(GREY, 255 * k * ease(t / 0.5)))
    for j, ln in enumerate(lines):
        q = ease((t - 0.15 - j * 0.12) / 0.55); d.text((x, y0 + j * lh + 12 * (1 - q)), ln, font=f, fill=A(WHITE, 255 * k * q))
    return finish(im, L)

def rows(t, dur, ttl, rws, side="right", foot=""):
    """fact sheet: rows [(label, value)]; '!X' -> bold value with filled dot, '+X' -> value with hollow dot"""
    im = blank(); k = inout(t, dur, 0.5, 0.5); im.alpha_composite(scrim(side, 250 * k)); im.alpha_composite(scrim(side, 120 * k))
    L = blank(); d = ImageDraw.Draw(L); w = 720; x = W - 128 - w if side == "right" else 128; n = len(rws); rh = 78
    y = max(150, (H - (n * rh + 120)) // 2)
    d.text((x, y), ttl, font=G(40, 700), fill=A(WHITE, 255 * k * ease(t / 0.5)))
    lw = int(w * ease((t - 0.1) / 0.8)); d.line([x, y + 66, x + lw, y + 66], fill=A(WHITE, 200 * k), width=2); y += 92
    step = max(0.3, min(0.7, (dur - 1.8) / max(1, n)))
    for i, (lb, v) in enumerate(rws):
        a = 255 * k * ease((t - 0.5 - i * step) / 0.4); yy = y + i * rh
        if a <= 1: continue
        d.line([x, yy + rh - 8, x + w, yy + rh - 8], fill=A(WHITE, a * 0.16), width=1)
        d.text((x, yy + 18), lb, font=G(30, 500), fill=A((226, 225, 221), a))
        if v and v[0] in "!+":
            vv = v[1:]; f = G(36, 750 if v[0] == "!" else 500); tw = f.getlength(vv)
            d.text((x + w, yy + 12), vv, font=f, fill=A(WHITE, a), anchor="ra")
            cx = x + w - tw - 26; cy = yy + 36
            if v[0] == "!": d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=A(WHITE, a))
            else: d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], outline=A(WHITE, a), width=2)
        elif v: d.text((x + w, yy + 12), v, font=G(36, 600), fill=A(WHITE, a), anchor="ra")
    if foot: d.text((x, y + n * rh + 18), foot, font=G(28, 400), fill=A(GREY, 255 * k * ease((t - 0.6 - n * step) / 0.5)))
    return finish(im, L)

def verdict(t, dur, text, sub="", c=""):
    im = blank(); k = inout(t, dur, 0.4, 0.45); im.alpha_composite(scrim("right", 190 * k))
    L = blank(); d = ImageDraw.Draw(L); q = ease(t / 0.6)
    d.text((W - 128, 400 + 14 * (1 - q)), text, font=G(104, 800), fill=A(WHITE, 255 * k * q), anchor="ra")
    if sub: d.text((W - 132, 538), sub, font=G(30, 400), fill=A(GREY, 255 * k * ease((t - 0.35) / 0.5)), anchor="ra")
    return finish(im, L)

def subs(t, dur, words, size=40, y=962):
    im = blank()
    if not words: return im
    f = G(size, 600); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(" ".join(x[0] for x in cur)) > 52 or w_[0].endswith((".", "?", "!")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = None
    for gr in groups:
        if gr[0][1] - 0.1 <= t <= gr[-1][2] + 0.6: g = gr
    if g is None: return im
    im.alpha_composite(scrim("bottom", 120)); L = blank(); d = ImageDraw.Draw(L)
    txt = " ".join(x[0] for x in g); x = (W - f.getlength(txt)) / 2
    for w_, s, e in g:
        d.text((x, y), w_, font=f, fill=A(WHITE, 255 if t >= s - 0.05 else 130)); x += f.getlength(w_ + " ")
    return finish(im, L)

def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im, "RGBA"); k = inout(t, dur, 0.3, 0.5)
    d.text((W - 44, H - 46), text, font=G(19, 400), fill=A((225, 225, 222), 170 * k), anchor="ra")
    return im

def peaks(t, dur, *a, **kw): return blank()

K.KINDS.update(iname=iname, name=name, date=date, number=number, quote=quote, title=title, rows=rows, verdict=verdict,
               subs=subs, source=source, peaks=peaks)
K.source = source

# ------------------------------------------------------------------ Jamaica kinds
YEARS = [1988, 1993, 1999, 2009, 2010, 2011, 2012, 2013, 2016, 2019]
def case(t, dur, num, nm, yr, event, substance, ruling, rc=""):
    """chapter card over the running footage: year, name big, two facts; a quiet year index at right"""
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("left", 235 * k))
    L = blank(); d = ImageDraw.Draw(L); x = 128; a = 255 * k
    d.text((x + 4, 250), f"{yr}  —  {event}", font=G(32, 500), fill=A(GREY, a * ease(t / 0.5)))
    q = ease((t - 0.1) / 0.7); d.text((x, 300 + 18 * (1 - q)), nm, font=G(150, 800), fill=A(WHITE, a * q))
    lw = int(820 * ease((t - 0.4) / 0.9)); d.line([x + 6, 500, x + 6 + lw, 500], fill=A(WHITE, a * 0.55), width=2)
    for i, (lb, v) in enumerate((("Substance", substance), ("Ruling", ruling))):
        q = ease((t - 0.9 - i * 0.45) / 0.5)
        if q <= 0: continue
        y = 548 + i * 128
        d.text((x + 6, y), lb, font=G(28, 400), fill=A(GREY, a * q))
        d.text((x + 4, y + 38 + 10 * (1 - q)), v, font=S(56, 450), fill=A(WHITE, a * q))
    return finish(im, L)

def calendar(t, dur, ttl, months, tests, foot="", count=None):
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 228 * k))
    L = blank(); d = ImageDraw.Draw(L); a = 255 * k
    d.text((150, 120), ttl, font=G(40, 700), fill=A(WHITE, a * ease(t / 0.5)))
    cols = len(months); cw = 272; x0 = (W - cols * cw) // 2 + 20; y0 = 290; bx = 28; gap = 7
    for m, (mn, nd) in enumerate(months):
        q = ease((t - 0.3 - m * 0.15) / 0.5)
        if q <= 0: continue
        x = x0 + m * cw; d.text((x, y0 - 52), mn, font=G(28, 600), fill=A(GREY, a * q))
        for dd in range(nd):
            r, c = divmod(dd, 7); xx = x + c * (bx + gap); yy = y0 + r * (bx + gap)
            if (m, dd + 1) in tests: d.rectangle([xx, yy, xx + bx, yy + bx], fill=A(WHITE, a * q))
            else: d.rectangle([xx, yy, xx + bx, yy + bx], outline=A(WHITE, a * q * 0.3), width=1)
    total = sum(nd for _, nd in months); cnt = len(tests) if count is None else count
    if t > 1.5:
        q = ease((t - 1.5) / 0.6); f = G(230, 800)
        d.text((150, 548 + 16 * (1 - q)), str(cnt), font=f, fill=A(WHITE, a * q))
        d.text((150 + f.getlength(str(cnt)) + 44, 660), "out-of-competition test", font=G(52, 700), fill=A(WHITE, a * q))
        d.text((150 + f.getlength(str(cnt)) + 46, 730), f"in {total} days", font=G(36, 400), fill=A(GREY, a * q))
    if foot and t > 2.3: d.text((152, 900), foot, font=S(48, 400), fill=A(WHITE, a * ease((t - 2.3) / 0.6)))
    return finish(im, L)

def medals(t, dur, ttl, games, note=""):
    im = blank(); k = inout(t, dur, 0.55, 0.5); im.alpha_composite(scrim("full", 228 * k))
    L = blank(); d = ImageDraw.Draw(L); a = 255 * k
    d.text((150, 130), ttl, font=G(40, 700), fill=A(WHITE, a * ease(t / 0.5)))
    y = 250; unit = 84
    for i, (g, tot, gold, hl) in enumerate(games):
        q = ease((t - 0.3 - i * 0.28) / 0.6)
        if q <= 0: continue
        yy = y + i * 116; al = a * q * (1 if hl else 0.55)
        d.text((150, yy + 8), g, font=G(36, 700 if hl else 500), fill=A(WHITE, al))
        x = 500; w = int(tot * unit * ease((t - 0.3 - i * 0.28) / 0.9)); gw = min(w, int(gold * unit))
        d.rectangle([x, yy + 8, x + w, yy + 52], outline=A(WHITE, al * 0.7), width=2)
        if gw: d.rectangle([x, yy + 8, x + gw, yy + 52], fill=A(WHITE, al))
        d.text((x + w + 28, yy), str(tot), font=G(50, 750), fill=A(WHITE, al))
        d.text((x + w + 28 + G(50, 750).getlength(str(tot)) + 16, yy + 18), f"medals  ·  {gold} gold", font=G(28, 400), fill=A(GREY, al))
    if note and t > 1.8: d.text((150, H - 150), note, font=G(28, 400), fill=A(GREY, a * ease((t - 1.8) / 0.5)))
    return finish(im, L)

PORT = {}
def _portrait(path, w, h, color=False):
    k = (path, w, h, color)
    if k not in PORT:
        im = Image.open(path).convert("RGB"); r = max(w / im.width, h / im.height)
        im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
        cx = (im.width - w) // 2; cy = max(0, min(im.height - h, int((im.height - h) * 0.25)))
        im = im.crop((cx, cy, cx + w, cy + h)); im = grade(im).resize((w, h)) if color else bw(im)
        PORT[k] = im.convert("RGBA")
    return PORT[k]

def circle(t, dur, center, names, foot="", photos=None):
    """the wall: him large in colour on the left, everyone around him who tested positive in black and white on the right"""
    photos = photos or {}; k = inout(t, dur, 0.6, 0.6); a = 255 * k
    im = Image.new("RGBA", (W, H), INK + (int(255 * k),)); L = blank(); d = ImageDraw.Draw(L)
    def tile(x, y, w, h, nm, sub, delay, big=False):
        q = ease((t - delay) / 0.6)
        if q <= 0: return
        pth = photos.get(nm)
        if pth and os.path.exists(pth):
            p = _portrait(pth, w, h, color=big).copy(); p.putalpha(int(255 * q * k)); L.alpha_composite(p, (int(x), int(y + 12 * (1 - q))))
        f1 = G(48 if big else 27, 750 if big else 650); f2 = G(30 if big else 22, 400)
        nm_lines = [nm] if big or f1.getlength(nm) <= w else nm.rsplit(" ", 1)
        for j, ln in enumerate(nm_lines): d.text((x, y + h + 16 + j * 32), ln, font=f1, fill=A(WHITE, a * q))
        d.text((x, y + h + (80 if big else 20 + 32 * len(nm_lines))), sub, font=f2, fill=A(GREY, a * q))
    tile(150, 130, 470, 600, center, "0 positive tests", 0.1, big=True)
    tw, th, gx, gy = 236, 286, 34, 158; x0 = W - 150 - 4 * tw - 3 * gx
    for i, (nm, sub) in enumerate(names[:8]):
        tile(x0 + (i % 4) * (tw + gx), 110 + (i // 4) * (th + gy), tw, th, nm, sub, 0.7 + i * 0.28)
    if foot and t > 0.9 + len(names) * 0.28: d.text((W // 2, H - 70), foot, font=S(46, 400), fill=A(WHITE, a * ease((t - 0.9 - len(names) * 0.28) / 0.6)), anchor="ma")
    im.alpha_composite(L); return im

def doc(t, dur, page, box=None, caption="", src=""):
    """a real document page: lies at a slight angle with a soft shadow, slow push in; outside `box` (x0,y0,x1,y1 as
    fractions of the page) dims after 0.9 s so one passage stays lit"""
    im = Image.new("RGBA", (W, H), (14, 14, 15, int(255 * inout(t, dur, 0.5, 0.5)))); k = inout(t, dur, 0.5, 0.5)
    key = ("doc", page)
    if key not in PORT: PORT[key] = Image.open(page).convert("RGB")
    pg = PORT[key]; s = 1.0 + 0.06 * (t / max(dur, 1))
    ph = int(H * 1.25 * s); pw = int(pg.width * ph / pg.height); p = pg.resize((pw, ph), Image.LANCZOS).convert("RGBA")
    if box:
        dm = ease((t - 0.9) / 0.8) * 0.5; x0, y0, x1, y1 = box
        m = Image.new("L", (pw, ph), int(255 * (1 - dm))); ImageDraw.Draw(m).rectangle([x0 * pw, y0 * ph, x1 * pw, y1 * ph], fill=255)
        dark = Image.new("RGBA", (pw, ph), (20, 20, 20, 255)); p = Image.composite(p, dark, m.filter(ImageFilter.GaussianBlur(6)))
        fy = (y0 + y1) / 2
    else: fy = 0.35
    p = p.rotate(-2.2, resample=Image.BICUBIC, expand=True)
    x = (W - p.width) // 2; y = int(H * 0.5 - p.height * fy)
    sh = Image.new("RGBA", p.size, (0, 0, 0, 0)); sh.putalpha(p.getchannel("A").point(lambda v: int(v * 0.6)).filter(ImageFilter.GaussianBlur(26)))
    pa = p.copy(); pa.putalpha(p.getchannel("A").point(lambda v: int(v * k)))
    im.alpha_composite(sh, (x + 18, y + 26)) if k > 0.5 else None; im.alpha_composite(pa, (x, y))
    L = blank(); d = ImageDraw.Draw(L)
    if caption: d.text((128, H - 120), caption, font=G(30, 500), fill=A(WHITE, 255 * k * ease((t - 0.6) / 0.5)))
    if src: d.text((128, H - 78), src, font=G(22, 400), fill=A(GREY, 255 * k))
    return finish(im, L)

K.KINDS.update(case=case, calendar=calendar, medals=medals, circle=circle, doc=doc)
