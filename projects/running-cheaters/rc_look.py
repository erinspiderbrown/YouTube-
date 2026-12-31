"""Running cheaters (Rosie Ruiz + Kip Litton) visual identity: "NO READ" (13 Dec 2026).
Story: two runners who were never seen on the course. Proof is an absence: no photo, no checkpoint, no chip read.
Motif: the timing sheet. Graphics are split tables (5K / 10K / HALF / 30K / FINISH) where the missing reads print as
a red "NO READ"; bibs (W50, 759) are the name tags; the painted Boston course line (blue + yellow) is the rule under
titles and chapter cards; photos get a photographer's frame counter and a red grease-pencil ring.
Type: Fraunces SemiBold/Italic (display + quotes), IBM Plex Mono (splits, frame counters, sources), Space Grotesk (labels).
Palette: asphalt, bib white, course blue, course yellow, timing red. Crisp modern grade, no grain."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
ASPH = (20, 22, 25); BIB = (240, 238, 232); BLUE = (28, 86, 168); YEL = (242, 196, 40); RED = (214, 52, 44); DIM = (128, 132, 138)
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
def disp(sz): return _f("Fraunces-SemiBold.ttf", sz)
def ital(sz): return _f("Fraunces-Italic.ttf", sz)
def mono(sz, wt="Medium"): return _f(f"IBMPlexMono-{wt}.ttf", sz)
def lab(sz, wt=600): return _f("SpaceGrotesk[wght].ttf", sz, (wt,))

def fill(im):
    im = im.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def grade(im):
    a = np.asarray(fill(im)).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.1 + 0.5, 0, 1)
    l = a.mean(2, keepdims=True); a = a + (1 - l) ** 2 * np.array([-0.02, -0.005, 0.02])
    s = a.mean(2, keepdims=True); a = s + (a - s) * 0.9
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 60, 2))

def shade(im, side="left", amt=0.78, width=0.62):
    a = np.asarray(im).astype(np.float32)
    x = np.linspace(0, 1, W)[None, :, None]
    if side == "left": m = np.clip((width - x) / width, 0, 1) ** 1.3 * amt
    elif side == "right": m = np.clip((x - (1 - width)) / width, 0, 1) ** 1.3 * amt
    else:
        y = np.linspace(0, 1, H)[:, None, None]; m = np.clip((y - 0.45) / 0.55, 0, 1) ** 1.2 * amt
    a = a * (1 - m) + np.array(ASPH) * m
    return Image.fromarray(a.astype(np.uint8))

def course_line(d, x, y, w, t=1.0):
    """the painted course line: blue over yellow, drawn left->right by t"""
    ww = int(w * t)
    d.rectangle([x, y, x + ww, y + 7], fill=BLUE); d.rectangle([x, y + 9, x + ww, y + 14], fill=YEL)

def bib(num, sz=1.0, name=None):
    """a race bib: white tag, four pin holes, big number"""
    w, h = int(330 * sz), int(220 * sz)
    im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([12, 14, w + 12, h + 14], 10 * sz, fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d.rounded_rectangle([6, 6, w + 6, h + 6], int(10 * sz), fill=BIB)
    d.rectangle([6, 6 + int(26 * sz), w + 6, 6 + int(36 * sz)], fill=BLUE)
    d.rectangle([6, 6 + int(38 * sz), w + 6, 6 + int(42 * sz)], fill=YEL)
    for px, py in ((22, 18), (w - 10, 18), (22, h - 8), (w - 10, h - 8)):
        d.ellipse([px * 1 - 6 * sz + 6, py - 6 * sz + 6, px + 6 * sz + 6, py + 6 * sz + 6], outline=DIM, width=max(1, int(2 * sz)))
    f = disp(int(120 * sz)); tw = d.textlength(num, font=f)
    d.text((6 + (w - tw) / 2, 6 + int(56 * sz)), num, font=f, fill=ASPH)
    if name:
        f2 = mono(int(20 * sz)); tw = d.textlength(name, font=f2)
        d.text((6 + (w - tw) / 2, 6 + h - int(40 * sz)), name, font=f2, fill=DIM)
    return im

def split_table(d, x, y, rows, title, t=1.0, rowh=64, w=620):
    """timing sheet. rows = [(checkpoint, value)] ; value None -> red NO READ"""
    d.text((x, y), title, font=mono(24, "SemiBold"), fill=YEL)
    y += 48
    n = int(len(rows) * t + 0.999)
    for i, (cp, v) in enumerate(rows[:n]):
        yy = y + i * rowh
        d.line([x, yy + rowh - 8, x + w, yy + rowh - 8], fill=(70, 74, 80), width=1)
        d.text((x, yy + 6), cp, font=mono(34), fill=BIB)
        if v is None or v.startswith("!"):
            f = mono(34, "SemiBold"); s = "NO READ" if v is None else v[1:]; tw = d.textlength(s, font=f)
            d.rectangle([x + w - tw - 22, yy + 4, x + w, yy + 50], outline=RED, width=3)
            d.text((x + w - tw - 11, yy + 6), s, font=f, fill=RED)
        else:
            f = mono(34, "SemiBold"); tw = d.textlength(v, font=f)
            d.text((x + w - tw, yy + 6), v, font=f, fill=BIB)

def ring(d, box, w=7):
    """red grease-pencil ring (two offset passes so it reads hand-drawn)"""
    x0, y0, x1, y1 = box
    d.ellipse([x0, y0, x1, y1], outline=RED, width=w)
    d.arc([x0 - 8, y0 + 5, x1 + 6, y1 - 3], 200, 520, fill=RED, width=max(2, w - 3))

def frame_counter(d, n, src):
    d.text((60, H - 66), f"FRAME {n:04d}", font=mono(22), fill=YEL)
    tw = d.textlength(src, font=mono(20, "Regular"))
    d.text((W - 60 - tw, H - 64), src, font=mono(20, "Regular"), fill=(200, 200, 196))

def quote(d, x, y, text, who, w=1000, sz=74):
    words = text.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=ital(sz)) > w and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    d.text((x - 6, y - sz * 0.55), "“", font=disp(int(sz * 1.9)), fill=YEL)
    for i, l in enumerate(lines): d.text((x + 60, y + i * sz * 1.18), l, font=ital(sz), fill=BIB)
    yy = y + len(lines) * sz * 1.18 + 26
    course_line(d, x + 62, int(yy), 90)
    d.text((x + 172, yy - 8), who, font=mono(26), fill=(210, 210, 204))

def chapter(n, title, sub, t=1.0):
    im = Image.new("RGB", (W, H), ASPH); d = ImageDraw.Draw(im)
    for i in range(0):   # faint timing-sheet rows behind
        yy = 120 + i * 64; d.line([140, yy, W - 140, yy], fill=(32, 35, 39), width=1)
        d.text((150, yy - 44), f"{i * 5 if i else 0:>2}K", font=mono(22, "Regular"), fill=(44, 47, 52))
    d.text((150, 400), f"PART {n}", font=mono(30, "SemiBold"), fill=YEL)
    d.text((146, 450), title, font=disp(130), fill=BIB)
    course_line(d, 150, 620, 760, t)
    d.text((150, 660), sub, font=mono(28, "Regular"), fill=DIM)
    return im
