"""Butch Reynolds visual identity: "THE DOCKET" (14 Dec 2026).
Story: a runner fighting a federation through paperwork: lab sheets, arbitration rulings, a Supreme Court order,
a $27.3M judgment that got vacated on a technicality. Proof lives on paper, and the paper is where they beat him.
Motif: court filings. Chapter cards are case captions ("REYNOLDS v. IAAF") with real citations (505 U.S. 1301,
23 F.3d 1110); the urine samples are specimen labels (H5 / H6) and the red pen ring is the one the lab drew on
the wrong code; numbers are typed onto an order sheet, and what got taken away gets a single red strike.
Type: Instrument Serif (display + italic quotes), Courier Prime (filings, labels, sources: court documents were
typed in Courier), Bricolage Grotesque (small labels only).
Palette: night ink, filing paper, red pen, evidence-tag manila. Clean modern grade, no grain."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math
F = "/home/user/YouTube-/tools/fonts/"
INK = (13, 17, 24); PAPER = (239, 234, 222); RED = (201, 53, 43); TAG = (205, 164, 94); DIM = (138, 143, 152); WHITE = (246, 244, 238)
W, H = 1920, 1080
_fc = {}
def _f(name, sz, var=None):
    k = (name, int(sz), var)
    if k not in _fc:
        f = ImageFont.truetype(F + name, int(sz))
        if var:
            try: f.set_variation_by_axes(var)
            except Exception: pass
        _fc[k] = f
    return _fc[k]
def disp(sz): return _f("InstrumentSerif-Regular.ttf", sz)
def ital(sz): return _f("InstrumentSerif-Italic.ttf", sz)
def court(sz, bold=False): return _f("CourierPrime-Bold.ttf" if bold else "CourierPrime-Regular.ttf", sz)
def lab(sz, wt=600): return _f("BricolageGrotesque[opsz,wdth,wght].ttf", sz, (14, 100, wt))

def fill(im):
    im = im.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def grade(im):
    a = np.asarray(fill(im)).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.08 + 0.5, 0, 1)
    l = a.mean(2, keepdims=True); a = a + (1 - l) ** 2 * np.array([-0.015, 0.0, 0.02]) + l ** 2 * np.array([0.015, 0.006, -0.01])
    s = a.mean(2, keepdims=True); a = s + (a - s) * 0.88
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 55, 2))

def shade(im, side="left", amt=0.8, width=0.62):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    x = np.linspace(0, 1, W)[None, :, None]
    g = np.clip((width - (x if side == "left" else 1 - x)) / width, 0, 1) ** 1.4 * amt
    a = a * (1 - g) + np.array(INK) * g
    return Image.fromarray(a.astype(np.uint8))

def rule(d, x, y, w, c=PAPER, a=255): d.line([(x, y), (x + w, y)], fill=c + (a,) if len(c) == 3 else c, width=2)

def pen_ring(d, box, w=6, seed=3, c=RED):
    """hand-drawn red pen ellipse, slightly overshooting where it closes"""
    x0, y0, x1, y1 = box; cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    rng = np.random.default_rng(seed); pts = []
    for i in range(140):
        t = -0.35 + i / 139 * (2 * math.pi + 0.55)
        j = 1 + 0.035 * math.sin(3 * t + seed) + 0.01 * rng.standard_normal()
        pts.append((cx + rx * j * math.cos(t), cy + ry * j * math.sin(t) - 6 * (t / (2 * math.pi))))
    d.line(pts, fill=c, width=w, joint="curve")

def strike(d, x0, y, x1, w=8, c=RED): d.line([(x0 - 10, y + 6), (x1 + 10, y - 6)], fill=c, width=w)

def caption(d, x, y, line1, line2, cite, c=PAPER):
    """case caption block like the top of a court filing"""
    d.text((x, y), line1, font=court(30, True), fill=c)
    d.text((x, y + 44), line2, font=court(26), fill=c)
    rule(d, x, y + 96, 760, c)
    d.text((x, y + 112), cite, font=court(22), fill=DIM)

def chapter(n, title, cite, sub=""):
    im = Image.new("RGBA", (W, H), INK + (255,)); d = ImageDraw.Draw(im)
    d.text((140, 250), f"EXHIBIT {n:02d}", font=court(30, True), fill=TAG)
    d.text((136, 300), title, font=disp(150), fill=WHITE)
    rule(d, 140, 500, 900, PAPER, 200)
    d.text((140, 524), cite, font=court(26), fill=DIM)
    if sub: d.text((140, 570), sub, font=court(26), fill=PAPER)
    return im

def specimen(code, line2, w=420, h=230, hot=False):
    """urine specimen label (manila tag, typed)"""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=TAG + (255,))
    d.ellipse([w - 52, 22, w - 30, 44], fill=INK + (255,))
    d.text((26, 20), "SPECIMEN", font=court(24, True), fill=INK)
    d.text((26, 58), code, font=court(96, True), fill=INK)
    d.text((26, 178), line2, font=court(22), fill=INK)
    return im

def quote(d, x, y, text, who, w=980, sz=78):
    words = text.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength("“" + t, font=ital(sz)) > w and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    for i, l in enumerate(lines):
        d.text((x, y + i * sz * 1.08), ("“" if i == 0 else "") + l + ("”" if i == len(lines) - 1 else ""), font=ital(sz), fill=WHITE)
    yy = y + len(lines) * sz * 1.08 + 26
    rule(d, x, yy, 80, RED); d.text((x, yy + 18), who, font=court(24), fill=PAPER)

def source(d, text): d.text((W - 60 - d.textlength(text, font=court(20)), H - 52), text, font=court(20), fill=DIM)

def name(d, x, y, nm, role):
    d.text((x, y), nm, font=disp(72), fill=WHITE)
    rule(d, x, y + 92, 64, RED)
    d.text((x, y + 108), role, font=court(24), fill=PAPER)
