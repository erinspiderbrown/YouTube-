"""Drug-test excuses visual identity: "THE PRINTOUT" (14 Dec 2026).
Story: every athlete here was caught by a lab result and answered it with a story. So the video is built like the
lab's own paperwork: each excuse is a SAMPLE with a chromatogram trace whose peak is labelled with what the lab
found, and a CLAIMED SOURCE field where the athlete's story gets typed in. The verdict lands as a result flag
(ADVERSE / NO FAULT / 8 YEARS). Numbers are read off the trace (a tiny 0.65 peak next to a 37 peak).
Type: Syne (wide display, names and titles), Martian Mono (printout data, fields, sources), Fraunces Italic (quotes).
Palette: lab-bench blue-black, clinical mint paper, nitrile-glove violet as the accent, a coral-red for ADVERSE,
specimen-cup amber only on the sample label. Clean modern grade, no grain. No pills, no glass boxes, no Anton/Bebas."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math
F = "/home/user/YouTube-/tools/fonts/"
BENCH = (11, 18, 22); MINT = (221, 235, 230); VIOLET = (128, 140, 255); CORAL = (255, 86, 104); AMBER = (227, 164, 71)
DIM = (120, 138, 140); WHITE = (246, 248, 246)
W, H = 1920, 1080
_fc = {}
def _f(name, sz, var=None):
    k = (name, int(sz), var)
    if k not in _fc:
        f = ImageFont.truetype(F + name, int(sz))
        if var:
            try: f.set_variation_by_axes(list(var))
            except Exception: pass
        _fc[k] = f
    return _fc[k]
def disp(sz, wt=700): return _f("Syne[wght].ttf", sz, (wt,))
def mono(sz, wt=400): return _f("MartianMono[wdth,wght].ttf", sz, (wt, 100))
def ital(sz): return _f("Fraunces-Italic.ttf", sz)

def fill(im):
    im = im.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def grade(im):
    """crisp, slightly cool clinical grade"""
    a = np.asarray(fill(im)).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.1 + 0.5, 0, 1)
    l = a.mean(2, keepdims=True); a = a + (1 - l) ** 2 * np.array([-0.02, 0.005, 0.025]) + l ** 2 * np.array([0.01, 0.01, -0.005])
    s = a.mean(2, keepdims=True); a = s + (a - s) * 0.86
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 55, 2))

def shade(im, side="left", amt=0.85, width=0.62):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    x = np.linspace(0, 1, W)[None, :, None]
    g = np.clip((width - (x if side == "left" else 1 - x)) / width, 0, 1) ** 1.4 * amt
    a = a * (1 - g) + np.array(BENCH) * g
    return Image.fromarray(a.astype(np.uint8))

def grid(d, x0, y0, x1, y1, step=60, a=26):
    for x in range(x0, x1 + 1, step): d.line([(x, y0), (x, y1)], fill=MINT + (a,), width=1)
    for y in range(y0, y1 + 1, step): d.line([(x0, y), (x1, y)], fill=MINT + (a,), width=1)

def trace(peaks, x0, x1, base, n=900, seed=4, p=1.0):
    """chromatogram points: baseline noise plus gaussian peaks [(pos 0-1, height px, width 0-1)]; p = drawn fraction"""
    rng = np.random.default_rng(seed); xs = np.linspace(0, 1, n)
    ys = 2.2 * np.sin(xs * 90) * rng.standard_normal(n) * 0.5
    for c, h, w in peaks: ys += h * np.exp(-((xs - c) / w) ** 2)
    m = max(2, int(n * max(0, min(1, p))))
    return [(x0 + xs[i] * (x1 - x0), base - ys[i]) for i in range(m)]

def draw_trace(d, pts, c=VIOLET, w=4, glow=True):
    if len(pts) < 2: return
    if glow: d.line(pts, fill=c + (60,), width=w + 8, joint="curve")
    d.line(pts, fill=c + (255,), width=w, joint="curve")

def peak_label(d, x, ytop, text, sub="", c=MINT, left=False):
    d.line([(x, ytop - 14), (x, ytop - 70)], fill=c + (200,), width=2)
    f1, f2 = mono(26, 700), mono(20)
    w = max(d.textlength(text, font=f1), d.textlength(sub, font=f2) if sub else 0)
    tx = x - 12 - w if left else x + 12
    d.text((tx, ytop - 92), text, font=f1, fill=c)
    if sub: d.text((tx, ytop - 56), sub, font=f2, fill=DIM)

def flag(d, x, y, text, c=CORAL, sz=30):
    f = mono(sz, 800); tw = d.textlength(text, font=f)
    d.rectangle([x, y, x + tw + 36, y + sz + 26], outline=c, width=3)
    d.text((x + 18, y + 10), text, font=f, fill=c)
    return tw + 36

def field(d, x, y, label, value, vc=WHITE, vsz=64, w=1000):
    d.text((x, y), label, font=mono(22, 600), fill=DIM)
    d.text((x, y + 34), value, font=disp(vsz, 700), fill=vc)
    d.line([(x, y + 34 + vsz * 1.25), (x + w, y + 34 + vsz * 1.25)], fill=MINT + (90,), width=2)

def sample_label(code, who, w=430, h=170):
    """specimen-cup label: amber band, bar code, sample code"""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 10, fill=MINT + (255,))
    d.rectangle([0, 0, w - 1, 34], fill=AMBER + (255,)); d.rounded_rectangle([0, 0, w - 1, 34], 10, fill=AMBER + (255,))
    d.text((16, 6), "SPECIMEN", font=mono(18, 700), fill=BENCH)
    d.text((16, 50), code, font=disp(44, 800), fill=BENCH)
    d.text((16, 124), who, font=mono(17, 500), fill=BENCH)
    rng = np.random.default_rng(len(code) * 7); x = w - 150
    for i in range(46):
        bw = int(rng.integers(1, 4))
        if rng.random() > 0.35: d.rectangle([x, 52, x + bw, 112], fill=BENCH + (255,))
        x += bw + 1
        if x > w - 18: break
    return im

def quote(d, x, y, text, who, w=980, sz=74):
    words = text.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength("“" + t, font=ital(sz)) > w and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    d.line([(x - 34, y + 10), (x - 34, y + len(lines) * sz * 1.1)], fill=VIOLET, width=5)
    for i, l in enumerate(lines):
        d.text((x, y + i * sz * 1.1), ("“" if i == 0 else "") + l + ("”" if i == len(lines) - 1 else ""), font=ital(sz), fill=WHITE)
    yy = y + len(lines) * sz * 1.1 + 22
    d.text((x, yy), who, font=mono(22, 500), fill=MINT)

def source(d, text): d.text((W - 60 - d.textlength(text, font=mono(17)), H - 48), text, font=mono(17), fill=DIM)

def chapter(n, name, substance, claimed, base_img=None):
    """SAMPLE card: header line, name, a trace whose peak names the substance, CLAIMED SOURCE field"""
    if base_img is not None:
        im = right_photo(base_img, 0.6).convert("RGBA")
    else:
        im = Image.new("RGBA", (W, H), BENCH + (255,))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((140, 150), f"SAMPLE {n:02d}", font=mono(28, 700), fill=VIOLET)
    d.text((140 + d.textlength(f"SAMPLE {n:02d}", font=mono(28, 700)) + 24, 150), "·  ADVERSE ANALYTICAL FINDING", font=mono(28, 400), fill=DIM)
    d.text((134, 200), name, font=disp(132, 800), fill=WHITE)
    grid(d, 140, 420, 1180, 700)
    pts = trace([(0.22, 30, 0.012), (0.48, 24, 0.01), (0.66, 210, 0.016), (0.84, 40, 0.012)], 140, 1180, 690)
    draw_trace(d, pts)
    peak_label(d, 140 + 0.66 * 1040, 690 - 210, substance.upper())
    d.text((140, 760), "CLAIMED SOURCE", font=mono(24, 700), fill=DIM)
    d.text((136, 796), claimed, font=ital(96), fill=AMBER)
    return im

def right_photo(img, frac=0.66):
    """photo graded and placed on the right part of the frame, fading into the bench colour on its left edge"""
    pw = int(W * frac); ph = grade(img).resize((pw, int(H * pw / W)), Image.LANCZOS)
    top = (ph.height - H) // 2 if ph.height > H else 0
    ph = grade(img)  # full-frame graded
    r = max(pw / ph.width, H / ph.height); ph = ph.resize((int(ph.width * r + .5), int(ph.height * r + .5)), Image.LANCZOS)
    ph = ph.crop(((ph.width - pw) // 2, (ph.height - H) // 2, (ph.width - pw) // 2 + pw, (ph.height - H) // 2 + H))
    c = Image.new("RGB", (W, H), BENCH)
    mk = Image.fromarray((np.clip(np.linspace(-0.05, 1.5, pw), 0, 1) ** 1.5 * 255).astype(np.uint8)[None, :].repeat(H, 0))
    c.paste(ph, (W - pw, 0), mk)
    return c
