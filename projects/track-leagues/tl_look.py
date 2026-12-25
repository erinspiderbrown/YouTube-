"""Track leagues doc ("How America Destroyed Its Own Running League") visual identity: THE BOOKS.
Fifty years of leagues told as an accountant would: entries opened, money in, money out, closed.
- Grade: crisp, neutral-warm, deep graphite shadows. Archive footage stays clean (no grain, no vintage wash).
- Palette: graphite #111213, slate #23272A, ledger cream #F2EDE2, ledger green #4F7D6B (the ruled lines of
  accounting paper), one accent: red ink #C23A2E, used only the way an accountant uses it: figures in
  parentheses for losses, a struck-through line when an entry closes, a drawn double rule under a total.
- Type: Instrument Serif (display: chapter titles, quotes, big figures), Martian Mono (tabular figures, dates,
  docket numbers), Schibsted Grotesk (small labels, sentence case, normal tracking).
- No pills, boxes, glass panels, yellow numbers or tracked caps. Graphics are paper and ink in a dark room.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance

FD = "/home/user/YouTube-/tools/fonts"
W, H = 1920, 1080
GRAPH = (17, 18, 19); SLATE = (35, 39, 42); CREAM = (242, 237, 226); GREEN = (79, 125, 107); RED = (194, 58, 46)
MUTE = (150, 154, 150); INKP = (28, 30, 30)

_FC = {}
def serif(sz, italic=False):
    k = ("s", sz, italic)
    if k not in _FC: _FC[k] = ImageFont.truetype(f"{FD}/InstrumentSerif-{'Italic' if italic else 'Regular'}.ttf", sz)
    return _FC[k]
def mono(sz, wght=420, wdth=100):
    k = ("m", sz, wght, wdth)
    if k not in _FC:
        f = ImageFont.truetype(f"{FD}/MartianMono[wdth,wght].ttf", sz)
        try: f.set_variation_by_axes([wdth, wght])
        except Exception: pass
        _FC[k] = f
    return _FC[k]
def grot(sz, wght=480):
    k = ("g", sz, wght)
    if k not in _FC:
        f = ImageFont.truetype(f"{FD}/SchibstedGrotesk-VF.ttf", sz)
        try: f.set_variation_by_axes([wght])
        except Exception: pass
        _FC[k] = f
    return _FC[k]


# ------------------------------------------------------------------ grade
def grade(im, sat=0.86, crush=0.05):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    l = a @ np.array([.299, .587, .114], np.float32)
    a = l[..., None] + (a - l[..., None]) * sat
    a = np.clip((a - crush) / (1 - crush), 0, 1)
    a = a * a * (3 - 2 * a) * 0.5 + a * 0.5
    sh = (1 - l)[..., None] ** 2
    a = a + sh * np.array([-0.006, 0.004, 0.012], np.float32)   # faint green-graphite shadows
    hi = l[..., None] ** 3
    a = a + hi * np.array([0.018, 0.012, -0.004], np.float32)   # cream highlights
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def vignette(im, k=0.5):
    y, x = np.mgrid[0:im.height, 0:im.width].astype(np.float32)
    d = ((x / im.width - .5) ** 2 * 1.2 + (y / im.height - .5) ** 2 * 1.6)
    m = np.clip(1 - d * k * 2.2, 0, 1) ** 1.4
    return Image.fromarray((np.asarray(im.convert("RGB")).astype(np.float32) * m[..., None]).clip(0, 255).astype(np.uint8))


def room(src=None, blur=40, dark=0.30):
    """Dark field: blurred darkened shot, or graphite with a soft top-left key light."""
    if src is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        l = np.clip(1.0 - ((xx / W - .3) ** 2 * 0.9 + (yy / H - .2) ** 2 * 1.2) * 1.4, 0, 1)
        a = np.array(GRAPH, np.float32) + (np.array(SLATE, np.float32) - np.array(GRAPH, np.float32)) * l[..., None] * 1.3
        return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    b = src.convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(grade(b, sat=0.35)).enhance(dark)


def ledger_lines(im, a=26, step=54, x0=0, margin=None):
    """Faint ruled ledger paper over a dark field (green rules + a red margin line)."""
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(step, H, step): d.line([(x0, y), (W, y)], fill=GREEN + (a,), width=1)
    if margin: d.line([(margin, 0), (margin, H)], fill=RED + (int(a * 1.4),), width=1)
    return im


def _persp(src_pts, dst_pts):
    A = []; B = []
    for (x, y), (u, v) in zip(dst_pts, src_pts):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, np.float64), np.array(B, np.float64)).tolist()


def place(canvas, card, quad, sh_off=(26, 34), sh_blur=42, sh_alpha=150):
    cw, ch = card.size
    warped = card.convert("RGBA").transform(canvas.size, Image.PERSPECTIVE, _persp([(0, 0), (cw, 0), (cw, ch), (0, ch)], quad), Image.BICUBIC)
    a = warped.split()[3].point(lambda v: min(sh_alpha, v))
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); sh.putalpha(a)
    canvas.alpha_composite(ImageChops.offset(sh, *sh_off).filter(ImageFilter.GaussianBlur(sh_blur)))
    canvas.alpha_composite(warped)
    return canvas


def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]


def wrap(d, s, f, maxw):
    out, cur = [], ""
    for w_ in s.split():
        t = (cur + " " + w_).strip()
        if tw(d, t, f) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w_
    return out + ([cur] if cur else [])


def double_rule(d, x0, x1, y, p=1.0, col=RED, a=255, w=3, gap=7):
    """Accountant's double underline under a total, drawn left to right."""
    xe = x0 + (x1 - x0) * max(0, min(1, p))
    if xe > x0:
        d.line([(x0, y), (xe, y)], fill=col + (a,), width=w)
        d.line([(x0, y + gap), (xe, y + gap)], fill=col + (a,), width=w)


def strike(d, x0, x1, y, p=1.0, col=RED, a=255, w=4):
    xe = x0 + (x1 - x0) * max(0, min(1, p))
    if xe > x0: d.line([(x0, y), (xe, y)], fill=col + (a,), width=w)


# ------------------------------------------------------------------ cards
def entry_card(bg, n, title, years, sub=None, reveal=1.0, closed=0.0):
    """Chapter card styled as a ledger entry: 'Entry 03', title in Instrument Serif, the open–close years in mono.
    closed (0..1) draws a red strike through the years when the entry closes."""
    im = ledger_lines(bg.convert("RGB").copy(), a=22, margin=170); d = ImageDraw.Draw(im, "RGBA")
    x0, y0 = 230, 360
    a = int(255 * min(1, reveal * 1.5))
    d.text((x0, y0 - 92), f"Entry {n:02d}", font=grot(30, 520), fill=MUTE + (a,))
    d.line([(x0, y0 - 40), (x0 + int(300 * min(1, reveal * 1.8)), y0 - 40)], fill=GREEN + (a,), width=2)
    f = serif(132)
    lines = wrap(d, title, f, W - x0 - 220)
    for i, ln in enumerate(lines): d.text((x0 - 4, y0 + i * 138), ln, font=f, fill=CREAM + (a,))
    yy = y0 + len(lines) * 138 + 34
    fm = mono(40, 380)
    d.text((x0, yy), years, font=fm, fill=CREAM + (int(a * .9),))
    if closed > 0: strike(d, x0 - 10, x0 + tw(d, years, fm) + 10, yy + 26, closed)
    if sub: d.text((x0, yy + 80), sub, font=grot(32, 420), fill=MUTE + (a,))
    return vignette(im, 0.45)


def lower_third(im, name, role, src, t=1.0):
    d = ImageDraw.Draw(im, "RGBA"); x, y = 140, H - 262; a = int(255 * min(1, t))
    sc = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sc)
    for i in range(300): sd.line([(0, H - i), (W, H - i)], fill=(8, 9, 9, int(150 * (1 - i / 300) ** 1.6 * t)))
    im = im.convert("RGBA"); im.alpha_composite(sc); d = ImageDraw.Draw(im, "RGBA")
    d.line([(x, y), (x + int(70 * t), y)], fill=GREEN + (a,), width=2)
    d.text((x, y + 14), name, font=serif(66), fill=CREAM + (a,))
    d.text((x, y + 96), role, font=grot(28, 450), fill=(214, 214, 208, a))
    d.text((x, y + 138), src, font=mono(19, 360), fill=MUTE + (int(a * .85),))
    return im.convert("RGB")


def source_tag(im, s):
    d = ImageDraw.Draw(im, "RGBA"); f = mono(17, 360)
    d.text((W - 56 - tw(d, s, f), H - 52), s, font=f, fill=(210, 210, 204, 165)); return im


def quote_card(bg, quote, who, when, reveal=1.0):
    im = ledger_lines(bg.convert("RGB").copy(), a=18); d = ImageDraw.Draw(im, "RGBA")
    f = serif(84, italic=True); x0 = 250
    lines = wrap(d, "\u201c" + quote + "\u201d", f, W - 2 * x0)
    lh = 100; y0 = H // 2 - (len(lines) * lh) // 2 - 50; a = int(255 * min(1, reveal * 1.3))
    for i, ln in enumerate(lines): d.text((x0 - (26 if i == 0 else 0), y0 + i * lh), ln, font=f, fill=CREAM + (a,))
    yb = y0 + len(lines) * lh + 46
    d.line([(x0, yb), (x0 + 56, yb)], fill=GREEN + (a,), width=2)
    d.text((x0 + 76, yb - 20), who, font=grot(30, 560), fill=(226, 224, 218, a))
    d.text((x0 + 76, yb + 22), when, font=mono(20, 360), fill=MUTE + (a,))
    return vignette(im, 0.45)


# ------------------------------------------------------------------ the ledger sheet (financial graphics)
def ledger_sheet(head, sub, rows, total=None, pw=1500, ph=1180, prog=1.0, hl=None):
    """A sheet of green-ruled ledger paper. rows = [(label, amount_str, is_loss)], total = (label, amount_str).
    prog (0..1) writes rows in one by one and finally draws the red double rule under the total."""
    pg = Image.new("RGBA", (pw, ph), CREAM + (255,))
    nz = np.random.default_rng(3).normal(0, 1.6, (ph, pw, 1)).astype(np.int16)
    a = np.asarray(pg).astype(np.int16); a[..., :3] = np.clip(a[..., :3] + nz, 0, 255); pg = Image.fromarray(a.astype(np.uint8))
    d = ImageDraw.Draw(pg, "RGBA")
    top = 230; step = 74
    for y in range(top, ph - 40, step): d.line([(40, y), (pw - 40, y)], fill=GREEN + (120,), width=2)
    xm = pw - 480; d.line([(xm, top - 74), (xm, ph - 40)], fill=GREEN + (150,), width=2)
    d.line([(110, 40), (110, ph - 40)], fill=RED + (110,), width=2)
    d.text((140, 70), head, font=serif(64), fill=INKP)
    d.text((140, 150), sub, font=mono(22, 380), fill=(90, 92, 88))
    n = len(rows) + (1 if total else 0)
    for i, (lab, amt, loss) in enumerate(rows):
        p = max(0, min(1, prog * n - i))
        if p <= 0: break
        y = top + i * step + 14
        al = int(255 * min(1, p * 2))
        d.text((150, y), lab, font=grot(34, 470), fill=INKP[:3] + (al,))
        fa = mono(36, 460); col = RED if loss else INKP
        d.text((pw - 90 - tw(d, amt, fa), y - 2), amt, font=fa, fill=col[:3] + (al,))
        if hl == i:
            d.line([(140, y + 52), (140 + (pw - 260) * min(1, p * 1.5), y + 52)], fill=RED + (200,), width=3)
    if total:
        p = max(0, min(1, prog * n - len(rows)))
        if p > 0:
            y = top + len(rows) * step + 14 + 20
            lab, amt = total; fa = mono(50, 600); al = int(255 * min(1, p * 2))
            d.text((150, y), lab, font=grot(38, 640), fill=INKP[:3] + (al,))
            x1 = pw - 90; x0 = x1 - tw(d, amt, fa)
            d.text((x0, y - 8), amt, font=fa, fill=RED + (al,))
            double_rule(d, x0 - 6, x1 + 6, y + 64, p * 1.4 - 0.3)
    return pg


def sheet_shot(page, push=0.0, tilt=0.06):
    bg = room(None).convert("RGBA")
    pw, ph = page.size; s = 0.80 + 0.06 * push
    cx, cy = W * 0.5, H * 0.53
    hw, hh = pw * s / 2, ph * s / 2; k = tilt
    quad = [(cx - hw * (1 - k), cy - hh), (cx + hw * (1 - k * .2), cy - hh * 1.03), (cx + hw * (1 + k * .4), cy + hh * 1.04), (cx - hw * (1 + k * .6), cy + hh)]
    place(bg, page, quad, sh_off=(30, 44), sh_blur=54, sh_alpha=175)
    out = bg.convert("RGB")
    bl = out.filter(ImageFilter.GaussianBlur(6))
    y = np.abs(np.linspace(0, 1, H) - 0.5)[:, None]
    m = Image.fromarray((np.clip((y - 0.30) * 4.0, 0, 1) * 255).astype(np.uint8)).resize((W, H))
    return vignette(Image.composite(bl, out, m), 0.4)


# ------------------------------------------------------------------ the timeline ledger
def timeline(entries, prog=1.0, focus=None, y0=None):
    """Horizontal ledger of leagues 1973 → 2026. entries = [(start, end, name, note)]. Each bar is an entry
    line; when prog passes its end it gets a red strike and the closing year."""
    im = ledger_lines(room(None), a=20).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    X0, X1 = 200, W - 160; Y = y0 or 250
    def xf(yr): return X0 + (yr - 1970) / (2028 - 1970) * (X1 - X0)
    for yr in range(1970, 2030, 10):
        x = xf(yr); d.line([(x, Y - 40), (x, H - 170)], fill=GREEN + (55,), width=1)
        d.text((x - 34, H - 150), str(yr), font=mono(24, 380), fill=MUTE + (220,))
    d.text((X0, Y - 130), "Pro track leagues in America", font=serif(58), fill=CREAM)
    d.text((X0, Y - 66), "Opened and closed, 1973 to 2025", font=grot(26, 430), fill=MUTE)
    rowh = (H - 190 - Y - 40) / max(1, len(entries))
    for i, (s, e, nm, note) in enumerate(entries):
        p = max(0, min(1, prog * len(entries) - i))
        if p <= 0: continue
        y = Y + 20 + i * rowh; a = int(255 * min(1, p * 2))
        dim = 0.4 if (focus is not None and focus != i) else 1.0
        xa, xb = xf(s), xf(max(e, s + 0.5))
        d.rounded_rectangle([xa, y + 46, xa + max(6, (xb - xa) * min(1, p * 1.6)), y + 58], radius=2, fill=CREAM + (int(a * dim),))
        tx = f"{s}\u2013{e}" if e != s else f"{s}"
        fn = grot(32, 580); ft = mono(24, 420)
        lx = xa if xa < W * 0.62 else xb - tw(d, nm, fn) - tw(d, tx, ft) - 28
        d.text((lx, y), nm, font=fn, fill=CREAM + (int(a * dim),))
        d.text((lx + tw(d, nm, fn) + 22, y + 6), tx, font=ft, fill=RED + (int(a * dim),))
        if note:
            fnn = grot(24, 420); nx = lx if xa < W * 0.62 else xb - tw(d, note, fnn)
            d.text((nx, y + 70), note, font=fnn, fill=MUTE + (int(a * dim * .9),))
    return vignette(im.convert("RGB"), 0.35)
