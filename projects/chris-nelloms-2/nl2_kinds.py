"""Chris Nelloms 2 identity THE RECORD (nl2_look.py) as animated overlay kinds (registers into modern.KINDS).
Bodoni Moda for questions, quotes and figures; Hanken Grotesk labels; Fragment Mono for dockets and dates.
Ink / steel / bone, one accent (oxblood) used only as thin drawn lines. Smooth eases, no slams, no boxes or pills.
The whole picture is matted to 2.39:1 in the build, so everything sits between y=138 and y=942."""
import sys, os
sys.path.insert(0, "/home/user/YouTube-/tools"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import modern as K
import nl2_look as L
from nl2_look import INK, STEEL, BONE, GREY, OX, bodoni, hanken, mono

W, H = 1920, 1080; TOP, BOT = 138, 942
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def sm(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def inout(t, dur, a=0.6, b=0.5): return min(ease(t / a) if a else 1, ease((dur - t) / b) if b else 1)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def C(c, a): return tuple(c[:3]) + (int(max(0, min(255, a))),)
_F = {}
def F(kind, sz, *a):
    k = (kind, sz) + a
    if k not in _F: _F[k] = {"b": bodoni, "bi": lambda s, w=560: bodoni(s, w, 18, True), "h": hanken, "m": mono}[kind](sz, *a)
    return _F[k]
def wrap(text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if f.getlength(s) > maxw and cur: out.append(cur); cur = w_
        else: cur = s
    return out + [cur]
_SC = {}
def scrim(kind, alpha):
    """Soft darkening layers: 'full' (cards), 'left' (figures), 'bottom' (lower thirds/subs)."""
    if kind not in _SC:
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        if kind == "bottom": m = np.clip((y - 0.45) / 0.45, 0, 1) ** 1.5 + 0 * x
        elif kind == "left": m = np.clip((0.75 - x) / 0.75, 0, 1) ** 1.1 * 0.9 + 0.1 + 0 * y
        else: m = 0.86 + 0.14 * np.clip(((x - .5) ** 2 + (y - .5) ** 2) / 0.45, 0, 1) + 0 * x * y
        _SC[kind] = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    im = Image.new("RGBA", (W, H), INK + (0,)); im.putalpha(_SC[kind].point(lambda v: int(v * alpha / 255))); return im
def soft(layer, r=10, a=150):
    s = layer.getchannel("A").filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a / 255))
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0)); sh.putalpha(s)
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, 3)); out.alpha_composite(layer); return out
def rule(d, x, y, w, p, a, col=OX, width=3):
    lw = int(w * ease(p))
    if lw > 0: d.line([x, y, x + lw, y], fill=C(col, a), width=width)

# ------------------------------------------------------------------ small pieces
def iname(t, dur, nm, role="", where=""):
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, 0.7, 0.6); dy = int(14 * (1 - ease(t / 0.8)))
    x, y = 150, BOT - 210
    rule(d, x, y, 56, t / 0.6, a)
    d.text((x, y + 16 + dy), nm, font=F("b", 58, 600, 20), fill=C(BONE, a))
    if role: d.text((x, y + 90 + dy), role, font=F("h", 28, 450), fill=C((206, 210, 214), a * ease((t - 0.2) / 0.6)))
    if where: d.text((x, y + 128 + dy), where, font=F("m", 21), fill=C(GREY, a * 0.85 * ease((t - 0.35) / 0.6)))
    im.alpha_composite(scrim("bottom", 120 * inout(t, dur, 0.6, 0.6))); im.alpha_composite(soft(lay)); return im
def name(t, dur, nm, sub=""): return iname(t, dur, nm, sub)
def illus(t, dur, text="Illustration"):
    im = blank(); d = ImageDraw.Draw(im); a = 170 * inout(t, dur, 0.5, 0.5)
    d.text((70, TOP + 30), text, font=F("m", 19), fill=C((215, 219, 222), a)); return im
def source(t, dur, text):
    im = blank()
    if not text: return im
    d = ImageDraw.Draw(im); f = F("m", 19); a = 175 * inout(t, dur, 0.5, 0.6)
    d.text((W - 60 - f.getlength(text), BOT - 46), text, font=f, fill=C((205, 210, 214), a)); return im
K.source = source
def date(t, dur, text, sub=""):
    """Dateline: mono, bottom-left, letters typed on, a short oxblood tick before it."""
    im = blank(); lay = blank(); d = ImageDraw.Draw(lay); a = 255 * inout(t, dur, 0.4, 0.5)
    n = int(len(text) * ease(t / 0.9)); x, y = 150, BOT - 120
    rule(d, x, y + 16, 26, t / 0.4, a)
    d.text((x + 44, y), text[:n], font=F("m", 30), fill=C(BONE, a))
    if sub: d.text((x + 44, y + 44), sub, font=F("h", 26, 400), fill=C(GREY, a * ease((t - 0.6) / 0.6)))
    im.alpha_composite(scrim("bottom", 110 * inout(t, dur))); im.alpha_composite(soft(lay)); return im
def subs(t, dur, words, size=40, y=None):
    """Soundbite subtitles: Hanken, bone; the word being said is full white, the rest of the line 62%."""
    im = blank(); y = y or BOT - 92; f = F("h", size, 520); cur = [w for w in words if w[1] <= t + 0.05]
    if not cur: return im
    i = len(cur) - 1; lines = []; line = []
    for j, w in enumerate(words):
        line.append((j, w))
        if f.getlength(" ".join(x[1][0] for x in line)) > 1300 or w[0].endswith((".", "?", "!")):
            lines.append(line); line = []
    if line: lines.append(line)
    li = next(k for k, ln in enumerate(lines) if any(j == i for j, _ in ln))
    if words[i][2] < t - 1.2 and i == len(words) - 1: return im
    ln = lines[li]; txt = " ".join(w[0] for _, w in ln); x = (W - f.getlength(txt)) / 2
    lay = blank(); d = ImageDraw.Draw(lay)
    for j, w in ln:
        col = C(BONE, 255) if j <= i else C(BONE, 150)
        d.text((x, y), w[0], font=f, fill=col); x += f.getlength(w[0] + " ")
    im.alpha_composite(soft(lay, 8, 190)); return im

# ------------------------------------------------------------------ cards (scrim over the moving shot, never a flat box)
def question(t, dur, n, q, sub=""):
    im = scrim("full", 236 * inout(t, dur, 0.5, 0.45)); lay = blank(); d = ImageDraw.Draw(lay)
    a = 255 * inout(t, dur, 0.9, 0.45); x0, y0 = 220, 420
    d.text((x0, y0 - 86), f"Question {n:02d}" if isinstance(n, int) else str(n), font=F("h", 30, 500), fill=C(GREY, a))
    rule(d, x0, y0 - 34, 380, (t - 0.1) / 0.9, a)
    f = F("bi", 118); lines = wrap(q, f, W - 2 * x0 - 80)
    for k, ln in enumerate(lines):
        p = ease((t - 0.3 - 0.18 * k) / 0.9); d.text((x0 - 4, y0 + k * 132 + int(18 * (1 - p))), ln, font=f, fill=C(BONE, a * p))
    if sub: d.text((x0, y0 + len(lines) * 132 + 30), sub, font=F("h", 32, 400), fill=C(GREY, a * ease((t - 0.9) / 0.7)))
    im.alpha_composite(lay); return im
def chapter(t, dur, num, ttl): return question(t, dur, num, ttl)
def quote(t, dur, text, who="", when=""):
    im = scrim("full", 222 * inout(t, dur, 0.5, 0.5)); lay = blank(); d = ImageDraw.Draw(lay)
    f = F("bi", 72); x0 = 250; lines = wrap("\u201c" + text + "\u201d", f, W - 2 * x0); lh = 92
    y0 = H // 2 - (len(lines) * lh) // 2 - 40; words_total = sum(len(l.split()) for l in lines); k = 0
    a = 255 * inout(t, dur, 0.3, 0.5); span = min(2.6, dur * 0.45)
    for i, ln in enumerate(lines):
        x = x0 - (20 if i == 0 else 0)
        for w_ in ln.split():
            p = ease((t - 0.25 - span * k / max(1, words_total)) / 0.5); k += 1
            d.text((x, y0 + i * lh + int(8 * (1 - p))), w_, font=f, fill=C(BONE, a * p)); x += f.getlength(w_ + " ")
    yb = y0 + len(lines) * lh + 38; pa = a * ease((t - span - 0.2) / 0.6)
    rule(d, x0, yb, 48, (t - span - 0.2) / 0.6, a)
    if who: d.text((x0 + 70, yb - 18), who, font=F("h", 30, 550), fill=C((224, 226, 228), pa))
    if when: d.text((x0 + 70, yb + 22), when, font=F("m", 22), fill=C(GREY, pa))
    im.alpha_composite(soft(lay, 12, 120)); return im
def comment(t, dur, text, meta="YouTube comment on my first video"):
    """A viewer comment: no handle, no avatar, no box. Hanken body, a thin oxblood rule at the left, mono meta."""
    im = scrim("full", 200 * inout(t, dur, 0.5, 0.5)); lay = blank(); d = ImageDraw.Draw(lay)
    f = F("h", 46, 430); lines = wrap(text, f, 1180); lh = 64; x0 = 380; y0 = H // 2 - (len(lines) * lh) // 2
    a = 255 * inout(t, dur, 0.7, 0.5)
    d.text((x0, y0 - 64), meta, font=F("m", 22), fill=C(GREY, a))
    hh = int((len(lines) * lh) * ease(t / 0.8)); d.line([x0 - 36, y0 + 6, x0 - 36, y0 + 6 + hh], fill=C(OX, a), width=3)
    for i, ln in enumerate(lines):
        p = ease((t - 0.2 - 0.12 * i) / 0.7); d.text((x0, y0 + i * lh + int(10 * (1 - p))), ln, font=f, fill=C(BONE, a * p))
    im.alpha_composite(soft(lay, 10, 130)); return im
def figure(t, dur, value, label="", sub=""):
    """A single figure, big Bodoni, left third; label in Hanken; the figure's rule draws under it."""
    im = scrim("left", 205 * inout(t, dur, 0.5, 0.5)); lay = blank(); d = ImageDraw.Draw(lay)
    a = 255 * inout(t, dur, 0.6, 0.5); x0, y0 = 170, 360
    f = F("b", 150, 720, 11); p = ease((t - 0.1) / 0.9)
    d.text((x0, y0 + int(20 * (1 - p))), value, font=f, fill=C(BONE, a * p))
    wv = f.getlength(value); rule(d, x0 + 4, y0 + 200, min(wv, 700), (t - 0.5) / 0.8, a)
    if label: d.text((x0 + 4, y0 + 226), label, font=F("h", 36, 480), fill=C((222, 224, 226), a * ease((t - 0.7) / 0.6)))
    if sub: d.text((x0 + 4, y0 + 278), sub, font=F("m", 22), fill=C(GREY, a * ease((t - 0.9) / 0.6)))
    im.alpha_composite(soft(lay, 12, 140)); return im
def rows(t, dur, header, items, foot=""):
    """Typeset record rows (counts, accounts): each row = (left mono, main text, right note, style). style 'x' strikes it through."""
    im = scrim("full", 228 * inout(t, dur, 0.5, 0.5)); lay = blank(); d = ImageDraw.Draw(lay)
    a = 255 * inout(t, dur, 0.5, 0.5); x0, x1 = 220, W - 220; y = 250
    d.text((x0, y), header, font=F("h", 30, 500), fill=C(GREY, a)); y += 62
    n = len(items); step = min(1.1, max(0.45, (dur - 2.0) / max(1, n)))
    for i, it in enumerate(items):
        left, main, right = it[:3]; st = it[3] if len(it) > 3 else ""
        p = ease((t - 0.4 - step * i) / 0.6); yy = y + i * 108
        d.line([x0, yy, x0 + int((x1 - x0) * p), yy], fill=C(GREY, a * 0.35), width=1)
        d.text((x0, yy + 30), left, font=F("m", 26), fill=C(GREY, a * p))
        fm = F("b", 46, 560, 18); d.text((x0 + 230, yy + 18), main, font=fm, fill=C(BONE if st != "x" else (150, 156, 160), a * p))
        if right:
            fr = F("h", 28, 560); d.text((x1 - fr.getlength(right), yy + 34), right, font=fr, fill=C(BONE if st == "hi" else GREY, a * p))
        if st == "x":
            q = ease((t - 0.9 - step * i) / 0.5); wv = fm.getlength(main)
            d.line([x0 + 226, yy + 46, x0 + 226 + int((wv + 8) * q), yy + 46], fill=C(OX, a), width=3)
        if st == "hi":
            rule(d, x0 + 230, yy + 82, fm.getlength(main), (t - 0.8 - step * i) / 0.6, a)
    if foot: d.text((x0, y + n * 108 + 26), foot, font=F("m", 22), fill=C(GREY, a * ease((t - 0.6 - step * n) / 0.6)))
    im.alpha_composite(soft(lay, 10, 120)); return im
def timeline(t, dur, items, header="", focus=None, span=(1990, 2040)):
    """The record as a single horizontal rail: years tick by, events land as oxblood marks with Bodoni labels above/below."""
    im = scrim("full", 228 * inout(t, dur, 0.5, 0.5)); lay = blank(); d = ImageDraw.Draw(lay)
    a = 255 * inout(t, dur, 0.5, 0.5); x0, x1, y = 170, W - 170, 560
    n = len(items); X = lambda i: x0 + 60 + (x1 - x0 - 120) * i / max(1, n - 1)
    pr = ease(t / 1.2); d.line([x0, y, x0 + int((x1 - x0) * pr), y], fill=C(GREY, a * 0.7), width=2)
    n = len(items); step = min(1.0, max(0.4, (dur - 2.2) / max(1, n)))
    for i, (yr, lab, sub) in enumerate(items):
        p = ease((t - 0.8 - step * i) / 0.6)
        if p <= 0: continue
        xx = X(i); up = i % 2 == 0; hot = (focus is None) or (i in (focus if isinstance(focus, (list, tuple)) else [focus]))
        col = OX if hot else GREY
        d.ellipse([xx - 7, y - 7, xx + 7, y + 7], fill=C(col, a * p))
        ly = y - 70 - int(30 * p) if up else y + 64
        d.line([xx, y - 10 if up else y + 10, xx, ly + (44 if up else -6)], fill=C(col, a * p * 0.8), width=2)
        fb = F("b", 38, 580, 16); fs = F("m", 20)
        tx = min(max(x0, xx - fb.getlength(lab) / 2), x1 - fb.getlength(lab))
        if up:
            d.text((tx, ly - 6), lab, font=fb, fill=C(BONE if hot else (170, 176, 180), a * p))
            d.text((tx, ly - 34), f"{yr}  {sub}".strip(), font=fs, fill=C(GREY, a * p))
        else:
            d.text((tx, ly), lab, font=fb, fill=C(BONE if hot else (170, 176, 180), a * p))
            d.text((tx, ly + 50), f"{yr}  {sub}".strip(), font=fs, fill=C(GREY, a * p))
    im.alpha_composite(soft(lay, 10, 120)); return im

# ------------------------------------------------------------------ court documents (full frame, shot at an angle)
DOCS = {
 "ca2001": (["IN THE COURT OF APPEALS OF OHIO", "SECOND APPELLATE DISTRICT", "MONTGOMERY COUNTY"],
            ["STATE OF OHIO, Plaintiff-Appellee,", "v.", "CHRISTOPHER R. NELLOMS, Defendant-Appellant.", "", "C.A. Case No. 18421", "",
             "The trial court stated at resentencing:", "\"The Court of Appeals, however, did not say those",
             "crimes were not committed. The jury here said that", "the crimes were committed and that you committed them.\"", "",
             "\"The jury found that the force that you used against", "the victim was the psychological control that a parent", "has over a child ...\""],
            "Opinion rendered June 1, 2001"),
 "ca6": (["UNITED STATES COURT OF APPEALS", "FOR THE SIXTH CIRCUIT"],
         ["CHRISTOPHER NELLOMS,", "Petitioner-Appellant,", "v.", "No. 04-4012", "", "\"In this case Nelloms does not argue that new",
          "evidence suggests that he was actually innocent of", "the crimes for which he was convicted in state court.\"", "",
          "AFFIRMED."],
         "Filed April 28, 2005"),
 "ca6b": (["UNITED STATES COURT OF APPEALS", "FOR THE SIXTH CIRCUIT"],
          ["No. 04-4012", "", "Nelloms moved for a new trial, claiming", "\"newly discovered evidence that [would] prove",
           "[Nelloms's] innocence on the remaining counts.\"", "", "The trial court denied the motion as untimely", "under Ohio Crim. R. 33(B)."],
          "Filed April 28, 2005"),
}
DOC_HL = {"ca2001": [7, 8], "ca6": [5, 6, 7], "ca6b": [3, 4]}
_PG = {}
def doc(t, dur, key, hl=None):
    if key not in _PG: _PG[key] = L.court_page(*DOCS[key])
    pg, pos = _PG[key]; hls = hl if hl is not None else DOC_HL.get(key, [])
    page = pg.copy(); dd = ImageDraw.Draw(page)
    for j, li in enumerate(hls):   # underline each key line in turn
        p = sm((t - 0.9 - 0.7 * j) / 0.7)
        if p > 0:
            x0, y0, x1, y1 = pos[li]; dd.line([(x0 - 6, y1 + 6), (x0 - 6 + (x1 - x0 + 12) * p, y1 + 6)], fill=OX + (255,), width=6)
    focus = hls[len(hls) // 2] if hls else len(pos) // 2
    fr = L.doc_shot(page, pos, focus, prog=0, push=sm(t / max(dur, 0.1)))
    a = int(255 * inout(t, dur, 0.4, 0.4)); fr = fr.convert("RGBA"); fr.putalpha(a); return fr

K.KINDS.update(iname=iname, name=name, illus=illus, source=source, date=date, subs=subs, question=question, chapter=chapter,
               quote=quote, comment=comment, figure=figure, rows=rows, timeline=timeline, doc=doc)

if __name__ == "__main__":   # style sheet of every kind over a real frame
    out = "/tmp/claude-0/s/851109951036/scratchpad/nl2/kinds"; os.makedirs(out, exist_ok=True)
    bg = Image.open("/tmp/claude-0/s/851109951036/scratchpad/nl2/sheet/_k90_400_142.png").convert("RGB").resize((W, H))
    bg = L.grade(bg).convert("RGBA")
    S_ = [("question", 2, "Was it payback?", "The shooting: August 1992 · The abuse, per prosecutors: from 1995"),
          ("quote", "I know I'm innocent. It feels like somebody stabbed me in the back.", "Chris Nelloms", "The Lantern · May 1998"),
          ("comment", "That shooting was years before any of those accusations. Dayton was a wild city back then."),
          ("figure", "40 to life", "Four life terms, back to back", "Sentenced February 1999 · resentenced June 2000"),
          ("rows", "The verdict · January 8, 1999", [("7 counts", "Rape", "Guilty", "hi"), ("1 count", "Felonious sexual penetration", "Guilty", "hi"),
                                               ("1 count", "Attempted rape", "Not guilty", "x"), ("1 count", "Dropped by the state", "", "x")]),
          ("timeline", [("Aug 1992", "Shot", ""), ("1995-97", "Abuse alleged", ""), ("May 1998", "Arrested", ""), ("Jan 1999", "Verdict", ""),
                        ("Apr 2005", "Last appeal lost", ""), ("Dec 2038", "First parole hearing", "")], "The record", [0, 1]),
          ("doc", "ca6"), ("iname", "Russ Rogers", "His coach at Ohio State", "The Lantern · 1998"), ("date", "AUGUST 2, 1992 · 2:00 A.M.", "Trotwood, Ohio")]
    ims = []
    for i, s in enumerate(S_):
        dur = 7.0; fr = bg.copy(); fr.alpha_composite(K.KINDS[s[0]](dur * 0.7, dur, *s[1:])); fr = L.letterbox(fr.convert("RGB"))
        fr.save(f"{out}/{i}_{s[0]}.jpg", quality=90); ims.append(fr.resize((640, 360)))
    g = Image.new("RGB", (1920, 1080)); [g.paste(im, ((i % 3) * 640, (i // 3) * 360)) for i, im in enumerate(ims)]; g.save(f"{out}/sheet.jpg", quality=90); print("ok")
