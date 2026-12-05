"""PHOTO FINISH: visual identity for the Kalen Walker video (5 Dec 2026).

Built from the story: a sprinter whose whole name rests on one clock reading (9.94) and one timed forty (4.15). Everything
looks like it came off a fully-automatic timing system / line-scan photo-finish camera.
  - type: Bricolage Grotesque (opsz/wdth/wght variable) for headlines, names, quotes and numbers; Martian Mono for
    timing data, labels and wind readings. No Inter/Anton/Bebas, no pills, no glass boxes, no yellow numbers.
  - palette: timing black, photo-finish print white, one accent: the laser-red finish line.
  - motifs: text is SCANNED in left to right like a line-scan camera (a thin red laser hairline leads, the column at the
    edge smears forward into a short slit-scan streak); a hundredths ruler (ticks every 0.01, labels every 0.05) under
    headlines; boards are photo-finish prints (white strip, ruler across the top, the finish hairline through it);
    a time scale that drops each race onto the clock.
Interface: frame(t, dur, *args) -> RGBA 1920x1080, registered into modern.KINDS (import after modern).
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from functools import lru_cache
import modern as K
from modern import W, H, ease, inout, seg, life, layer

FD = "/home/user/YouTube-/tools/fonts"
BG_ = f"{FD}/BricolageGrotesque[opsz,wdth,wght].ttf"; MM_ = f"{FD}/MartianMono[wdth,wght].ttf"
BLACK = (10, 10, 12); PRINT = (238, 236, 230); RED = (255, 48, 40); MUTE = (150, 150, 152); WHITE = (246, 246, 244)
DIM = (150, 150, 150)


@lru_cache(256)
def _font(path, size, axes):
    f = ImageFont.truetype(path, int(size))
    try: f.set_variation_by_axes(list(axes))
    except Exception: pass
    return f


def BG(s, wght=800, wdth=100): return _font(BG_, s, (min(96, max(12, s)), wght, wdth))    # opsz, wght, wdth
def MM(s, wght=500, wdth=100): return _font(MM_, s, (wght, wdth))


def tw(txt, f, tr=0): return sum(f.getlength(c) for c in txt) + tr * max(0, len(txt) - 1)


def tdraw(d, x, y, txt, f, fill, tr=0, anchor="l"):
    w = tw(txt, f, tr)
    if anchor == "c": x -= w / 2
    elif anchor == "r": x -= w
    for c in txt: d.text((x, y), c, font=f, fill=fill, anchor="ls"); x += f.getlength(c) + tr
    return w


def fade(im, k):
    if k >= 1: return im
    o = im.copy(); o.putalpha(im.split()[3].point(lambda v: int(v * max(0, k)))); return o


def shade(im, r=12, a=0.5):
    al = im.split()[3]; out = layer()
    dk = Image.new("RGBA", im.size, (0, 0, 0, 0)); dk.putalpha(al.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a)))
    out.alpha_composite(dk, (0, 4)); out.alpha_composite(im); return out


def scrim(a, where="full"):
    im = layer()
    if a <= 0: return im
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = BLACK
    if where == "full": g[..., 3] = int(255 * a)
    else:
        y = np.arange(H, dtype=np.float32); ramp = np.clip((y - H * 0.42) / (H * 0.58), 0, 1) ** 1.3
        g[..., 3] = (255 * a * ramp)[:, None].astype(np.uint8)
    return Image.fromarray(g, "RGBA")


def scan(im, k, x0=None, x1=None, laser=True, streak=70):
    """Line-scan reveal: everything left of the edge is drawn; the column at the edge smears forward (slit-scan) and a
    red laser hairline rides the edge. x0..x1 = the span the edge travels (default: the drawing's own bounds)."""
    if k >= 1: return im
    if k <= 0: return layer()
    bb = im.getbbox()
    if not bb: return im
    x0 = bb[0] - 6 if x0 is None else x0; x1 = bb[2] + 6 if x1 is None else x1
    e = int(x0 + (x1 - x0) * ease(k)); a = np.asarray(im).copy()
    a[:, max(0, e):, 3] = 0
    out = Image.fromarray(a, "RGBA")
    if 0 < e < W and streak > 0:
        src = np.asarray(im)[:, max(0, e - 2):e + 1].astype(np.float32).mean(1)  # H x 4
        n = min(streak, W - e)
        if n > 0:
            fall = np.linspace(0.55, 0, n, dtype=np.float32) ** 1.6
            st = np.repeat(src[:, None, :], n, 1); st[..., 3] *= fall[None, :]
            out.alpha_composite(Image.fromarray(st.clip(0, 255).astype(np.uint8), "RGBA"), (e, 0))
    if laser and 0 < e < W:
        y0, y1 = bb[1] - 26, bb[3] + 26; d = ImageDraw.Draw(out)
        d.line([(e, y0), (e, y1)], fill=RED + (255,), width=2)
        gl = layer(); ImageDraw.Draw(gl).line([(e, y0), (e, y1)], fill=RED + (200,), width=8)
        out.alpha_composite(gl.filter(ImageFilter.GaussianBlur(6)))
    return out


def ruler(d, x0, x1, y, a, lo=9.90, hi=10.40, col=WHITE, labels=True, step_lab=0.05):
    """Hundredths ruler: a tick per 0.01, taller per 0.05, mono labels."""
    if x1 <= x0 or a <= 0: return
    n = int(round((hi - lo) / 0.01)); f = MM(15, 400)
    d.line([(x0, y), (x1, y)], fill=col + (int(170 * a),), width=1)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; big = (i % int(round(step_lab / 0.01)) == 0)
        d.line([(x, y), (x, y + (14 if big else 6))], fill=col + (int((200 if big else 110) * a),), width=1)
        if big and labels: tdraw(d, x, y + 36, f"{lo + i * 0.01:.2f}", f, col + (int(170 * a),), 0, "c")


def ticks(d, x0, x1, y, a, col=WHITE, every=12):
    """Plain timing ticks (no numbers) used as a rule under headlines; grows with x1."""
    if x1 <= x0 or a <= 0: return
    d.line([(x0, y), (x1, y)], fill=col + (int(160 * a),), width=1)
    i = 0; x = x0
    while x <= x1:
        d.line([(x, y), (x, y + (12 if i % 5 == 0 else 5))], fill=col + (int((190 if i % 5 == 0 else 100) * a),), width=1); x += every; i += 1


def _roll(final, k):
    digs = [c for c in final if c.isdigit()]
    if not digs or k >= 1: return final
    val = int("".join(digs)); cur = str(int(val * k)).zfill(len(digs)); it = iter(cur)
    return "".join(next(it) if c.isdigit() else c for c in final)


def _print(w, h, seed=0):
    """Photo-finish print: clean white strip, faint vertical scan banding, ruler margin at the top."""
    rng = np.random.default_rng(seed)
    col = np.array(PRINT, np.float32)[None, None, :] + rng.normal(0, 1.2, (1, w, 1)) + rng.normal(0, 0.8, (h, w, 1))
    a = np.full((h, w, 1), 252, np.float32)
    return Image.fromarray(np.concatenate([col, a], -1).clip(0, 255).astype(np.uint8), "RGBA")


# ------------------------------------------------------------------ kinds
def subs(t, dur, words, size=46):
    """Interview subtitles: Bricolage Medium, the spoken word bright, the rest dim; a red hundredth-tick under the word."""
    f = BG(size, 560); maxw = W - 520; lines, cur = [], []
    for w in words:
        if cur and f.getlength(" ".join(x[0] for x in cur + [w])) > maxw: lines.append(cur); cur = []
        cur.append(w)
    if cur: lines.append(cur)
    pages = [lines[i:i + 2] for i in range(0, len(lines), 2)]; curp = None
    for pg in pages:
        if t >= pg[0][0][1] - 0.15: curp = pg
    if not curp: return layer()
    a = curp[0][0][1]; b = curp[-1][-1][2]; nxt = [p for p in pages if p[0][0][1] > a]; end = (nxt[0][0][0][1] - 0.05) if nxt else b + 0.7
    k = ease(seg(t, a - 0.15, a + 0.12)) * (1 - ease(seg(t, end - 0.15, end + 0.1)))
    if k <= 0: return layer()
    im = layer(); d = ImageDraw.Draw(im); lh = size * 1.3; y0 = H - 104 - (len(curp) - 1) * lh
    for li, ln in enumerate(curp):
        x = W / 2 - f.getlength(" ".join(w[0] for w in ln)) / 2
        for w, w0, w1 in ln:
            on = ease(seg(t, w0 - 0.04, w0 + 0.1)); ww = f.getlength(w)
            c = tuple(int(DIM[i] + (WHITE[i] - DIM[i]) * on) for i in range(3))
            d.text((x, y0 + li * lh), w, font=f, fill=c + (int(255 * k),), anchor="ls")
            u = ease(seg(t, w0, w0 + 0.08)) * (1 - ease(seg(t, w1 + 0.05, w1 + 0.3)))
            if u > 0: d.line([(x, y0 + li * lh + 11), (x + 14, y0 + li * lh + 11)], fill=RED + (int(255 * k * u),), width=3)
            x += f.getlength(w + " ")
    band = layer(); ImageDraw.Draw(band).rectangle([0, y0 - size * 1.3, W, H], fill=(0, 0, 0, int(110 * k)))
    band = band.filter(ImageFilter.GaussianBlur(30)); band.alpha_composite(shade(im, 8, 0.8)); return band


def iname(t, dur, nm, role, where=""):
    """Name as a start-list entry: mono 'LANE' line, name scanned in, a ticked timing rule growing underneath."""
    L = min(dur, 5.0); k = 1 - inout(seg(t, L - 0.45, L))
    if k <= 0: return layer()
    im = layer(); d = ImageDraw.Draw(im); x, y = 120, 200
    fN = BG(70, 780, 92); wN = fN.getlength(nm)
    tdraw(d, x, y - 84, (where or "").upper(), MM(17, 500), MUTE + (int(255 * ease(seg(t, 0.3, 0.8))),), 3)
    tx = layer(); ImageDraw.Draw(tx).text((x - 3, y), nm, font=fN, fill=WHITE + (255,), anchor="ls")
    im.alpha_composite(scan(tx, seg(t, 0.0, 0.7)))
    if role: tdraw(d, x, y + 50, role.upper(), MM(20, 600), RED + (int(255 * ease(seg(t, 0.45, 0.9))),), 2)
    ticks(d, x, x + max(wN, 420) * ease(seg(t, 0.25, 1.0)), y + 16, 1)
    return fade(shade(im, 14, 0.65), k)


def name(t, dur, nm, sub, side="l"): return iname(t, dur, nm, sub, "")


def title(t, dur, kicker, headline, pos="bl", code=None):
    """Lower headline: red mono kicker, big Bricolage headline scanned in, a timing rule underneath."""
    k = life(t, dur, 0.5, 0.45); out = scrim(0.64 * k, "bottom")
    im = layer(); d = ImageDraw.Draw(im); x, y = 130, H - 178
    f = BG(128, 800, 88)
    while f.getlength(headline) > W - 260: f = BG(f.size - 6, 800, 88)
    hw = f.getlength(headline)
    tdraw(d, x, y - f.size - 24, kicker.upper(), MM(24, 600), RED + (int(255 * ease(seg(t, 0.1, 0.5))),), 3)
    tx = layer(); ImageDraw.Draw(tx).text((x - 4, y), headline, font=f, fill=WHITE + (255,), anchor="ls")
    im.alpha_composite(scan(tx, seg(t, 0.1, 0.9)))
    ticks(d, x, x + max(hw, 620) * ease(seg(t, 0.3, 1.1)), y + 36, 0.9)
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def number(t, dur, value, label, sub="", scale=None):
    """A clock reading: big Bricolage figures rolling while the laser scans them in; optional hundredths ruler with the
    value marked on it in red (scale=(lo, hi))."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.7 * k)
    f = BG(260, 800, 84)
    while f.getlength(value) > W - 360: f = BG(f.size - 10, 800, 84)
    im = layer(); d = ImageDraw.Draw(im); cy = H / 2 + 50
    tx = layer(); ImageDraw.Draw(tx).text((W / 2, cy), _roll(value, ease(seg(t, 0.05, 0.8))), font=f, fill=WHITE + (255,), anchor="ms")
    im.alpha_composite(scan(tx, seg(t, 0.0, 0.75)))
    g = ease(seg(t, 0.35, 1.0)); x0, x1 = W / 2 - 520, W / 2 + 520
    if scale:
        lo, hi = scale; ruler(d, x0, x0 + (x1 - x0) * g, cy + 62, g, lo, hi)
        try:
            v = float(value); xv = x0 + (x1 - x0) * (v - lo) / (hi - lo); m = ease(seg(t, 0.9, 1.3))
            if m > 0: d.line([(xv, cy + 40), (xv, cy + 90)], fill=RED + (int(255 * m),), width=4)
        except ValueError: pass
        ly = cy + 170
    else:
        ticks(d, W / 2 - 300 * g, W / 2 + 300 * g, cy + 60, g); ly = cy + 140
    tdraw(d, W / 2, ly, label.upper(), MM(30, 600), RED + (int(255 * ease(seg(t, 0.4, 0.9))),), 3, "c")
    if sub: tdraw(d, W / 2, ly + 44, sub.upper(), MM(20, 400), (205, 205, 205) + (int(235 * ease(seg(t, 0.9, 1.4))),), 2, "c")
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def chapter(t, dur, num, ttl):
    """Chapter slate: near-black, a full-height laser sweeps across and leaves the title behind; mono 'HEAT 03' and a
    hundredths ruler along the bottom."""
    k = life(t, dur, 0.4, 0.5); out = scrim(0.9 * k); fo = 1 - inout(seg(t, dur - 0.5, dur))
    fT = BG(150, 800, 86)
    while fT.getlength(ttl) > 1500: fT = BG(fT.size - 6, 800, 86)
    im = layer(); d = ImageDraw.Draw(im)
    tx = layer(); td = ImageDraw.Draw(tx); td.text((W / 2, H / 2 + 60), ttl, font=fT, fill=WHITE + (255,), anchor="ms")
    tdraw(td, W / 2, H / 2 - 90, f"HEAT {num}", MM(26, 600), RED + (255,), 6, "c")
    im.alpha_composite(scan(tx, seg(t, 0.15, 1.0), 0, W, streak=120))
    g = ease(seg(t, 0.4, 1.3)); ruler(d, 160, 160 + (W - 320) * g, H - 150, g * 0.8, 9.90, 10.40)
    out.alpha_composite(fade(im, fo)); return out


def date(t, dur, text, sub=""):
    k = life(t, dur, 0.5, 0.5); out = scrim(0.55 * k); im = layer(); d = ImageDraw.Draw(im)
    f = BG(116, 780, 90)
    tx = layer(); ImageDraw.Draw(tx).text((W / 2, H / 2 + 40), text, font=f, fill=WHITE + (255,), anchor="ms")
    im.alpha_composite(scan(tx, seg(t, 0.05, 0.8)))
    if sub: tdraw(d, W / 2, H / 2 + 112, sub.upper(), MM(24, 600), RED + (int(240 * ease(seg(t, 0.5, 1.0))),), 3, "c")
    out.alpha_composite(fade(shade(im, 14), 1 - inout(seg(t, dur - 0.5, dur)))); return out


def wipe(t, dur, lines, kicker="", pos="c", size=112):
    """Statement: Bricolage lines scanned in one by one; the last line in laser red."""
    k = life(t, dur, 0.4, 0.45); out = scrim(0.72 * k)
    f = BG(size, 800, 88)
    for ln in lines:
        while f.getlength(ln) > W - 260: f = BG(f.size - 6, 800, 88)
    im = layer(); d = ImageDraw.Draw(im); lh = f.size * 1.12; y = H / 2 - (len(lines) - 1) * lh / 2 + f.size * 0.3
    if kicker: tdraw(d, W / 2, y - f.size - 20, kicker.upper(), MM(24, 600), MUTE + (240,), 4, "c")
    for i, ln in enumerate(lines):
        col = RED if (i == len(lines) - 1 and len(lines) > 1) else WHITE
        ly = layer(); ImageDraw.Draw(ly).text((W / 2, y + i * lh), ln, font=f, fill=col + (255,), anchor="ms")
        im.alpha_composite(scan(ly, seg(t, 0.1 + 0.4 * i, 0.75 + 0.4 * i)))
    out.alpha_composite(fade(shade(im, 16), 1 - inout(seg(t, dur - 0.45, dur)))); return out


def quote(t, dur, text, who=""):
    """On-screen quote: Bricolage Regular words settle in left-aligned, a tall red hairline at the left, mono attribution."""
    out = scrim(0.72 * life(t, dur, 0.5, 0.45)); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = BG(70, 420, 96); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > 1300: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    lh = 88; bh = len(lines) * lh; x0 = 300; y0 = H / 2 - bh / 2 + 50
    im = layer(); d = ImageDraw.Draw(im)
    g = ease(seg(t, 0, 0.5)); d.line([(x0 - 60, y0 - 70), (x0 - 60, y0 - 70 + (bh + 40) * g)], fill=RED + (255,), width=3)
    n = len(words); per = min(0.2, max(0.07, dur * 0.4 / max(1, n))); i = 0
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            a = ease(seg(t, 0.25 + i * per, 0.25 + i * per + 0.35)); dx = (1 - a) * 14
            d.text((x + dx, y0 + li * lh), wd, font=f, fill=WHITE + (int(255 * a),), anchor="ls"); x += f.getlength(wd + " "); i += 1
    if who:
        a = ease(seg(t, 0.25 + n * per, 0.85 + n * per)); yy = y0 + bh + 20
        tdraw(d, x0, yy, "— " + who.upper(), MM(22, 500), MUTE + (int(255 * a),), 2)
    out.alpha_composite(fade(shade(im, 18, 0.6), fo)); return out


def board(t, dur, kicker, rows, note="", cols=("", "", "")):
    """Photo-finish print / results sheet: white strip, mono header + hundredths ruler margin, rows scanned in like the
    camera passing; the highlight row in laser red with the finish hairline through the time column.
    rows = (label, value, note, highlight)."""
    k = life(t, dur, 0.45, 0.45); out = scrim(0.6 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    n = len(rows); rh = min(78, int(640 / max(1, n))); pw = 1360; ph = n * rh + 200 + (44 if note else 0)
    pl = _print(pw, ph, n); d = ImageDraw.Draw(pl); x0, x1, x2 = 60, 860, pw - 60
    tdraw(d, x0, 66, kicker.upper(), MM(24, 700), BLACK + (255,), 2)
    ruler(d, x0, x2, 88, 0.9, 0, 1, BLACK, labels=False, step_lab=0.05)
    for j, c in enumerate(cols):
        if c: tdraw(d, (x0, x1, x2)[j], 150, c.upper(), MM(15, 500), MUTE + (255,), 2, ("l", "l", "r")[j])
    fl = BG(int(rh * 0.44), 650, 96); fv = BG(int(rh * 0.6), 800, 88); fn = MM(int(rh * 0.24), 500)
    for i, (a, b, c, hi) in enumerate(rows):
        kr = ease(seg(t, 0.35 + i * 0.18, 0.65 + i * 0.18))
        if kr <= 0: continue
        y = 172 + i * rh + rh * 0.68; col = RED if hi else BLACK
        d.text((x0, y), a, font=fl, fill=col + (int(255 * kr),), anchor="ls")
        d.text((x1, y + 4), b, font=fv, fill=col + (int(255 * kr),), anchor="ls")
        tdraw(d, x2, y - 2, c.upper(), fn, (RED if hi else (110, 110, 112)) + (int(255 * kr),), 1, "r")
        d.line([(x0, 172 + (i + 1) * rh), (x2, 172 + (i + 1) * rh)], fill=BLACK + (int(30 * kr),), width=1)
    if note: tdraw(d, x0, ph - 34, note.upper(), MM(17, 500), (110, 110, 112) + (int(255 * ease(seg(t, 0.6 + n * 0.18, 1.1 + n * 0.18))),), 1)
    fx = x1 - 22; d.line([(fx, 100), (fx, ph - 60)], fill=RED + (150,), width=2)       # the finish line through the times
    im = layer(); px = int(W / 2 - pw / 2); py = int(H / 2 - ph / 2); im.alpha_composite(pl, (px, py))
    im = scan(im, seg(t, 0.0, 0.6), px - 4, px + pw + 4)
    out.alpha_composite(fade(shade(im, 26, 0.6), k * fo)); return out


def scale(t, dur, kicker, marks, lo=9.90, hi=10.40, ref=None, note=""):
    """Every race on the clock: a big hundredths ruler; each mark (label, value, legal?) drops onto it in order;
    `ref` (e.g. 9.94) is the red finish hairline. Windy (illegal) marks are hollow."""
    k = life(t, dur, 0.5, 0.5); out = scrim(0.78 * k); fo = 1 - inout(seg(t, dur - 0.5, dur))
    im = layer(); d = ImageDraw.Draw(im); x0, x1, y = 170, W - 170, H / 2 + 120
    tdraw(d, x0, 210, kicker.upper(), MM(26, 700), WHITE + (int(255 * ease(seg(t, 0.1, 0.5))),), 3)
    g = ease(seg(t, 0.1, 0.9)); ruler(d, x0, x0 + (x1 - x0) * g, y, g, lo, hi)
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    if ref is not None:
        r = ease(seg(t, 0.7, 1.2)); xr = X(ref)
        if r > 0:
            d.line([(xr, y - 330 * r), (xr, y + 8)], fill=RED + (255,), width=3)
            tdraw(d, xr + 14, y - 300, f"{ref:.2f}", MM(30, 700), RED + (int(255 * r),), 1)
    lanes = {}
    for i, (lab, v, legal) in enumerate(marks):
        a = ease(seg(t, 1.1 + i * 0.32, 1.45 + i * 0.32))
        if a <= 0: continue
        xv = X(v); lane = lanes.get(round(v, 2), 0); lanes[round(v, 2)] = lane + 1
        yy = y - 40 - lane * 44 - (1 - a) * 60; r = 13
        if legal: d.ellipse([xv - r, yy - r, xv + r, yy + r], fill=WHITE + (int(255 * a),))
        else: d.ellipse([xv - r, yy - r, xv + r, yy + r], outline=WHITE + (int(255 * a),), width=3)
        if lab: tdraw(d, xv, yy - 30, lab.upper(), MM(15, 500), (210, 210, 210) + (int(230 * a),), 1, "c")
    if note: tdraw(d, x0, H - 120, note.upper(), MM(18, 500), MUTE + (int(255 * ease(seg(t, 1.5, 2.0))),), 1)
    out.alpha_composite(fade(shade(im, 14, 0.6), fo)); return out


def headline(t, dur, outlet, text, date_=""):
    k = life(t, dur, 0.5, 0.45); out = scrim(0.55 * k); fo = 1 - inout(seg(t, dur - 0.45, dur))
    f = BG(64, 700, 92); words = text.split(); lines, cur = [], []
    for wd in words:
        if cur and f.getlength(" ".join(cur + [wd])) > 1100: lines.append(cur); cur = []
        cur.append(wd)
    if cur: lines.append(cur)
    pw = 1240; ph = 190 + len(lines) * 80; pl = _print(pw, ph, len(text) % 5); d = ImageDraw.Draw(pl)
    tdraw(d, 64, 70, outlet.upper(), MM(22, 700), RED + (255,), 3); ticks(d, 64, pw - 64, 90, 1, BLACK, 14)
    if date_: tdraw(d, pw - 64, 70, date_.upper(), MM(18, 500), MUTE + (255,), 1, "r")
    for i, ln in enumerate(lines):
        a = ease(seg(t, 0.3 + i * 0.25, 0.8 + i * 0.25)); d.text((64, 178 + i * 80), " ".join(ln), font=f, fill=BLACK + (int(255 * a),), anchor="ls")
    im = layer(); px, py = int(W / 2 - pw / 2), int(H / 2 - ph / 2); im.alpha_composite(pl, (px, py))
    im = scan(im, seg(t, 0.0, 0.55), px - 4, px + pw + 4)
    out.alpha_composite(fade(shade(im, 30, 0.7), k * fo)); return out


def stamp(t, dur, text, sub="", col=None):
    """A result code like a timing system prints it (DNF, 18TH, +1.1 WIND): mono caps in a thin red bracket, upper right,
    scanned in. Never over a face in the middle."""
    k = life(t, dur, 0.3, 0.45)
    if k <= 0: return layer()
    col = col or RED; fT = MM(44, 800); fS = MM(20, 500)
    wT = max(tw(text.upper(), fT, 4), tw(sub.upper(), fS, 2) if sub else 0) + 60
    s = layer(); d = ImageDraw.Draw(s); x1 = W - 120; x0 = x1 - wT; y0 = 120; hT = 130 if sub else 90
    for xx, dx in ((x0, 22), (x1, -22)):
        d.line([(xx, y0), (xx, y0 + hT)], fill=col + (255,), width=3)
        d.line([(xx, y0), (xx + dx, y0)], fill=col + (255,), width=3); d.line([(xx, y0 + hT), (xx + dx, y0 + hT)], fill=col + (255,), width=3)
    tdraw(d, (x0 + x1) / 2, y0 + 62, text.upper(), fT, WHITE + (255,), 4, "c")
    if sub: tdraw(d, (x0 + x1) / 2, y0 + 104, sub.upper(), fS, col + (255,), 2, "c")
    return fade(shade(scan(s, seg(t, 0.0, 0.4), x0 - 6, x1 + 6), 8, 0.6), k)


def source(t, dur, text):
    im = layer(); a = life(t, dur, 0.4, 0.3)
    if a <= 0: return im
    d = ImageDraw.Draw(im); f = MM(16, 500); txt = text.upper(); w = tw(txt, f, 1)
    tdraw(d, W - 64 - w, H - 48, txt, f, WHITE + (int(195 * a),), 1)
    d.line([(W - 64 - w - 18, H - 62), (W - 64 - w - 18, H - 44)], fill=RED + (int(230 * a),), width=2)
    return shade(im, 5, 0.6)


K.KINDS.update(subs=subs, iname=iname, name=name, title=title, number=number, chapter=chapter, date=date, wipe=wipe,
               quote=quote, board=board, stamp=stamp, headline=headline, scale=scale)
K.source = source


if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); bgs = [Image.open(p).convert("RGBA").resize((W, H)) for p in sys.argv[2:]]
    ws = [(w, 0.28 * i, 0.28 * i + 0.24) for i, w in enumerate("It's not that I'm good at the 60 and bad at the 100.".split())]
    heat = [("Kalen Walker · Iowa", "9.94", "PB · was 10.06", 1), ("Kendrick Thomas", "10.03", "", 0), ("Christian Snow", "10.04", "", 0),
            ("Tristyn Flores", "10.05", "PB · was 10.37", 0), ("J. Campbell", "10.12", "", 0), ("Rodrick Pleasant", "10.16", "PB · was 10.38", 0),
            ("T. Williams", "10.24", "", 0), ("Rolle", "10.26", "", 0)]
    since = [("May 30 '25", 9.94, 1), ("NCAA semi", 10.23, 1), ("", 10.13, 1), ("", 10.12, 0), ("", 10.30, 1), ("", 10.19, 1),
             ("", 10.27, 1), ("", 10.25, 1), ("USAs", 10.15, 0)]
    tests = [("title", 4, ("title", "Kinnick Stadium · Oct 26, 2024", "4.15 at halftime"), 1.3, 0),
             ("number", 4, ("number", "9.94", "NCAA West · Texas A&M", "May 30, 2025 · wind +1.1", (9.80, 10.40)), 1.6, 1),
             ("board", 6, ("board", "Men's 100m · quarterfinal heat 2 · wind +1.1", heat, "6 of 8 ran lifetime bests", ("Athlete", "Time", "")), 3.2, 1),
             ("scale", 6, ("scale", "Every 100 since the 9.94", since, 9.90, 10.40, 9.94, "hollow = wind-aided"), 4.6, 1),
             ("chapter", 4, ("chapter", "04", "One Windy Night"), 1.6, 0),
             ("iname", 5, ("iname", "Kalen Walker", "Sprinter · Iowa", "Eddyville, Iowa"), 1.2, 0),
             ("quote", 5, ("quote", "If I'm just healthy, I'm good. It's not that I'm good at the 60 and bad at the 100.", "Kalen Walker, 2026"), 3.5, 0),
             ("subs", 5, ("subs", ws), 2.2, 0),
             ("stamp", 3, ("stamp", "18th", "NCAA semis · 10.23"), 1.2, 0),
             ("wipe", 4, ("wipe", ["One good night.", "Every race since."], ""), 2.6, 1)]
    for nm, dur, spec, at, bi in tests:
        fr = bgs[min(bi, len(bgs) - 1)].copy(); fr.alpha_composite(K.KINDS[spec[0]](at, dur, *spec[1:])); fr.convert("RGB").save(f"{o}/{nm}.jpg", quality=86)
    # mid-scan check frame
    fr = bgs[0].copy(); fr.alpha_composite(K.KINDS["title"](0.45, 4, "Kinnick Stadium · Oct 26, 2024", "4.15 at halftime")); fr.convert("RGB").save(f"{o}/title_scan.jpg", quality=86)
    print("ok")
