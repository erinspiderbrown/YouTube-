"""Track leagues doc identity THE BOOKS (tl_look.py) as animated overlay kinds (registers into modern.KINDS).
Instrument Serif for titles/quotes, Martian Mono for money and dates, Schibsted Grotesk for labels.
Graphite / cream / ledger green, red only for losses, strikes and the accountant's double rule. Smooth eases, no slams."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
import tl_look as L
from tl_look import GRAPH, CREAM, GREEN, RED, MUTE, serif, mono, grot, tw, wrap

W, H = 1920, 1080
MUTE = (184, 188, 180)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def inout(t, dur, a=0.6, b=0.5): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def C(c, a): return tuple(c[:3]) + (int(max(0, min(255, a))),)
_SC = {}
def scrim(kind, alpha):
    if kind not in _SC:
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        if kind == "bottom": m = np.clip((y - 0.5) / 0.45, 0, 1) ** 1.5 + 0 * x
        elif kind == "left": m = np.clip((0.78 - x) / 0.78, 0, 1) ** 1.1 * 0.92 + 0.08 + 0 * y
        else: m = 0.84 + 0.16 * np.clip(((x - .5) ** 2 + (y - .5) ** 2) / 0.45, 0, 1) + 0 * x * y
        _SC[kind] = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    im = Image.new("RGBA", (W, H), (10, 11, 11, 0)); im.putalpha(_SC[kind].point(lambda v: int(v * alpha / 255))); return im
def soft(layer, r=10, a=140):
    s = layer.getchannel("A").filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a / 255))
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0)); sh.putalpha(s)
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, 3)); out.alpha_composite(layer); return out
def fade_full(img, a):
    img = img.convert("RGBA"); img.putalpha(int(255 * max(0, min(1, a)))); return img

# ------------------------------------------------------------------ small overlays
def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); f = mono(17, 360); a = 170 * inout(t, dur, 0.5, 0.6)
    d.text((W - 56 - tw(d, text, f), H - 52), text, font=f, fill=C((214, 214, 206), a)); return im
K.source = source

def iname(t, dur, nm, role="", where=""):
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, 0.7, 0.6); dy = int(12 * (1 - ease(t / 0.8)))
    x, y = 140, H - 262
    d.line([(x, y), (x + int(70 * ease(t / 0.6)), y)], fill=C(GREEN, a), width=2)
    d.text((x, y + 12 + dy), nm, font=serif(66), fill=C(CREAM, a))
    if role: d.text((x, y + 96 + dy), role, font=grot(28, 450), fill=C((214, 214, 208), a * ease((t - .2) / .6)))
    if where: d.text((x, y + 138 + dy), where, font=mono(19, 360), fill=C(MUTE, a * .85 * ease((t - .35) / .6)))
    im.alpha_composite(scrim("bottom", 150 * inout(t, dur, .6, .6))); im.alpha_composite(soft(lay)); return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)

def date(t, dur, text, sub=""):
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, .6, .5)
    x, y = 140, 150; f = mono(34, 460)
    d.text((x, y), text, font=f, fill=C(CREAM, a))
    d.line([(x, y + 56), (x + int(tw(d, text, f) * ease((t - .1) / .7)), y + 56)], fill=C(GREEN, a), width=2)
    if sub: d.text((x, y + 74), sub, font=grot(26, 440), fill=C((206, 206, 200), a * ease((t - .3) / .6)))
    im.alpha_composite(soft(lay)); return im

def subs(t, dur, words, size=40, y=None):
    """Soundbite captions: one clean line at a time (up to ~7 words), Schibsted, cream on a soft bottom scrim."""
    im = blank()
    if not words: return im
    lines, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 7 or w[0].endswith((".", "?", "!", ",")) and len(cur) >= 4: lines.append(cur); cur = []
    if cur: lines.append(cur)
    act = None
    for ln in lines:
        if ln[0][1] - 0.1 <= t <= ln[-1][2] + 0.35: act = ln
    if act is None:
        prev = [ln for ln in lines if ln[-1][2] < t]
        if prev and t - prev[-1][-1][2] < 0.6: act = prev[-1]
    if act is None: return im
    lay = blank(); d = ImageDraw.Draw(lay); f = grot(size, 520); txt = " ".join(w[0] for w in act)
    yy = y or (H - 150); x = (W - tw(d, txt, f)) // 2
    d.text((x, yy), txt, font=f, fill=C(CREAM, 245))
    im.alpha_composite(scrim("bottom", 110)); im.alpha_composite(soft(lay, 8, 190)); return im

def fig(t, dur, value, label="", sub=""):
    """A figure entered into the books: big Martian Mono amount, written in, red double rule under it."""
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, .5, .5)
    x, y = 150, 330; f = mono(124, 640)
    n = len(value); shown = value[:max(0, min(n, int(n * ease(t / 0.9) + 0.999)))]
    d.text((x, y), shown, font=f, fill=C(RED if value.startswith(("-", "\u2212", "(")) else CREAM, a))
    vw = tw(d, value, f)
    L.double_rule(d, x - 4, x + vw + 8, y + 150, ease((t - 0.7) / 0.6), RED, int(a))
    if label: d.text((x, y + 190), label, font=serif(52), fill=C(CREAM, a * ease((t - .4) / .6)))
    if sub: d.text((x, y + 262), sub, font=mono(22, 380), fill=C(MUTE, a * ease((t - .6) / .6)))
    im.alpha_composite(scrim("left", 220 * inout(t, dur, .5, .5))); im.alpha_composite(soft(lay)); return im

def quote(t, dur, text, who="", when=""):
    """On-screen quote of a real, sourced statement: Instrument Serif italic over a left scrim, attribution in mono."""
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, .7, .5)
    f = serif(70 if len(text) < 90 else 60, italic=True); x0 = 160
    lines = wrap(d, "\u201c" + text + "\u201d", f, 1180); lh = 84 if len(text) < 90 else 74
    y0 = H // 2 - (len(lines) * lh) // 2 - 40
    for i, ln in enumerate(lines):
        ai = a * ease((t - 0.08 * i) / 0.6)
        d.text((x0 - (22 if i == 0 else 0), y0 + i * lh + int(10 * (1 - ease((t - .08 * i) / .7)))), ln, font=f, fill=C(CREAM, ai))
    yb = y0 + len(lines) * lh + 40
    d.line([(x0, yb), (x0 + int(56 * ease((t - .3) / .5)), yb)], fill=C(GREEN, a), width=2)
    if who: d.text((x0 + 76, yb - 20), who, font=grot(30, 560), fill=C((226, 224, 218), a * ease((t - .4) / .5)))
    if when: d.text((x0 + 76, yb + 22), when, font=mono(20, 360), fill=C(MUTE, a * ease((t - .5) / .5)))
    im.alpha_composite(scrim("left", 205 * inout(t, dur, .6, .5))); im.alpha_composite(soft(lay)); return im

def roster(t, dur, head, names, foot=""):
    """Names written into the books one by one (the ITA signings)."""
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, .5, .6)
    x, y = 160, 210
    d.text((x, y), head, font=serif(60), fill=C(CREAM, a))
    d.line([(x, y + 84), (x + int(520 * ease(t / .8)), y + 84)], fill=C(GREEN, a), width=2)
    per = max(0.18, min(0.42, (dur - 1.6) / max(1, len(names))))
    col = 2 if len(names) > 6 else 1; rows = (len(names) + col - 1) // col
    for i, nm in enumerate(names):
        p = ease((t - 0.5 - i * per) / 0.5)
        if p <= 0: continue
        cx = x + (i // rows) * 640; cy = y + 120 + (i % rows) * 62
        if isinstance(nm, (list, tuple)): nm, ev = nm
        else: ev = ""
        d.text((cx + int(14 * (1 - p)), cy), nm, font=grot(36, 540), fill=C(CREAM, a * p))
        if ev: d.text((cx + 14 + tw(d, nm, grot(36, 540)) + 16, cy + 9), ev, font=mono(20, 380), fill=C(MUTE, a * p))
    if foot: d.text((x, y + 140 + rows * 62), foot, font=mono(22, 380), fill=C(MUTE, a * ease((t - dur * .6) / .6)))
    im.alpha_composite(scrim("left", 236 * inout(t, dur, .5, .6))); im.alpha_composite(soft(lay)); return im

def stat(t, dur, rows, head="", foot=""):
    """A short column of figures over the picture (label ... amount), entries written in; loss amounts in red."""
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, .5, .6)
    x, y, w = 160, 250, 1060
    if head:
        d.text((x, y - 90), head, font=serif(56), fill=C(CREAM, a))
        d.line([(x, y - 18), (x + int(w * ease(t / .8)), y - 18)], fill=C(GREEN, a * .8), width=2)
    for i, r in enumerate(rows):
        lab, amt = r[0], r[1]; loss = len(r) > 2 and r[2]
        p = ease((t - 0.35 - i * 0.45) / 0.5)
        if p <= 0: continue
        yy = y + 20 + i * 86
        d.text((x, yy), lab, font=grot(38, 560), fill=C(CREAM, a * p))
        fa = mono(48, 660); d.text((x + w - tw(d, amt, fa), yy - 4), amt, font=fa, fill=C(RED if loss else CREAM, a * p))
        d.line([(x, yy + 66), (x + w, yy + 66)], fill=C(GREEN, a * p * .45), width=1)
    if foot: d.text((x, y + 40 + len(rows) * 86), foot, font=mono(21, 380), fill=C(MUTE, a * ease((t - .4 - len(rows) * .45) / .6)))
    im.alpha_composite(scrim("left", 238 * inout(t, dur, .5, .6))); im.alpha_composite(soft(lay)); return im

# ------------------------------------------------------------------ full-frame cards (opaque, fade in/out)
_ROOM = {}
def _room():
    if "r" not in _ROOM: _ROOM["r"] = L.room(None)
    return _ROOM["r"]
def entry(t, dur, n, title, years, sub=None, closes=0):
    """Chapter card: ledger 'Entry 0n'; when closes=1 the years get a red strike as the card holds."""
    rv = ease(t / 0.9); cl = ease((t - 1.3) / 0.7) if closes else 0.0
    img = L.entry_card(_room(), n, title, years, sub, reveal=rv, closed=cl)
    return fade_full(img, inout(t, dur, .45, .5))
def sheet(t, dur, head, sub, rows, total=None, hl=None, src=""):
    """Ledger sheet in a dark room: rows written in one by one, red total with the double rule."""
    prog = min(1.0, max(0.0, (t - 0.3) / max(1.0, dur * 0.62)))
    pg = L.ledger_sheet(head, sub, [tuple(r) for r in rows], tuple(total) if total else None, prog=prog, hl=hl)
    img = L.sheet_shot(pg, push=t / max(dur, 1))
    if src: img = L.source_tag(img, src)
    return fade_full(img, inout(t, dur, .4, .45))
def tline(t, dur, entries, focus=None):
    prog = min(1.0, max(0.0, (t - 0.2) / max(0.8, dur * 0.5)))
    img = L.timeline([tuple(e) for e in entries], prog=prog, focus=focus)
    return fade_full(img, inout(t, dur, .4, .45))
def qcard(t, dur, text, who, when):
    img = L.quote_card(_room(), text, who, when, reveal=ease(t / .9))
    return fade_full(img, inout(t, dur, .45, .5))

K.KINDS.update(source=source, iname=iname, name=name, date=date, subs=subs, fig=fig, quote=quote, roster=roster, stat=stat,
               entry=entry, chapter=lambda t, dur, n, ttl: entry(t, dur, int(n), ttl, ""), sheet=sheet, tline=tline, qcard=qcard)

if __name__ == "__main__":   # style check: python3 tl_kinds.py OUTDIR BG.jpg
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    bg = Image.open(sys.argv[2]).convert("RGBA").resize((W, H))
    tests = [("fig", ("fig", "$40.6M", "in liabilities", "Chapter 11 filing · Dec. 2025")),
             ("quote", ("quote", "Track doesn't have a demand problem. The demand is there. The supply is the problem.", "Michael Johnson", "business interview")),
             ("roster", ("roster", "ITA signings, 1973", [("Jim Ryun", "mile"), ("Kip Keino", "1500"), ("Lee Evans", "400"), ("Bob Seagren", "pole vault"), ("Randy Matson", "shot"), ("Wyomia Tyus", "100")], "International Track Association")),
             ("stat", ("stat", [("Revenue, 2025", "$1.8M"), ("Liabilities", "$40.6M", 1)], "Grand Slam Track", "Chapter 11 filing")),
             ("iname", ("iname", "Michael Johnson", "Founder, Grand Slam Track", "The Telegraph · Aug. 2026")),
             ("subs", ("subs", [("we", 0, .3), ("had", .3, .5), ("a", .5, .6), ("catastrophic", .6, 1.2), ("capital", 1.2, 1.6), ("issue", 1.6, 2.0)]))]
    for nm, spec in tests:
        dur = 6.0; fr = bg.copy(); fr.alpha_composite(K.KINDS[spec[0]](dur * 0.7 if nm != "subs" else 1.0, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    for nm, spec in [("entry", ("entry", 7, "Grand Slam Track", "2024\u20132025", "Michael Johnson's league", 1))]:
        K.KINDS[spec[0]](4.0, 6.0, *spec[1:]).convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    print("ok")
