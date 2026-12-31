"""Fred Kerley identity "PHOTO FINISH vs COUNTDOWN" (20 Dec 2026).
Story: the ban was supposed to stop his clock, but it ran the other way. Two surfaces:
FINISH = the photo-finish image: a thin cyan finish line, a time ruler with fine ticks along the bottom edge,
         times set huge in Bricolage Grotesque (condensed, heavy), sharp and modern.
COUNTDOWN = the ban clock: cold amber hairlines and a timeline 2025 -> 2028 with markers, IBM Plex Mono labels.
Other people's words: Fraunces Italic. Labels/sources: IBM Plex Mono small, sentence case.
No pills, glass boxes, yellow highlighted numbers, red stamps, Inter/Anton/Bebas or tracked caps."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
CYAN = (92, 225, 230)      # the finish line
AMBER = (255, 159, 28)     # the ban clock (lines and digits only, never a fill)
INK = (9, 11, 14); ICE = (238, 241, 244); MUTE = (138, 146, 156)
_fc = {}
def B(sz, wght=800, wdth=78):
    k = ("B", sz, wght, wdth)
    if k not in _fc:
        f = ImageFont.truetype(F + "BricolageGrotesque[opsz,wdth,wght].ttf", int(sz))
        try: f.set_variation_by_axes([96, min(wght, 800), max(75, wdth)])
        except Exception: pass
        _fc[k] = f
    return _fc[k]
def Q(sz):
    k = ("Q", sz)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + "Fraunces-Italic.ttf", int(sz))
    return _fc[k]
def M(sz, bold=False):
    k = ("M", sz, bold)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("IBMPlexMono-SemiBold.ttf" if bold else "IBMPlexMono-Regular.ttf"), int(sz))
    return _fc[k]

def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))

def grade(im, sat=0.92, con=1.08, bright=1.0, vig=0.35, cool=0.04):
    """crisp modern grade: slightly cool shadows, no grain"""
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    lum = a.mean(2, keepdims=True) / 255
    a = a + (1 - lum) * np.array([-8, 0, 10]) * cool * 25
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def shade(im, side="left", width=1000, alpha=215):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(ov); W, H = im.size
    for i in range(width):
        x = i if side == "left" else W - 1 - i
        g.line((x, 0, x, H), fill=INK + (int(alpha * (1 - i / width) ** 1.5),))
    return Image.alpha_composite(im.convert("RGBA"), ov)

def finish_line(d, x, y0=0, y1=1080, glow=True):
    if glow:
        for w, a in ((14, 30), (7, 60)): d.line((x, y0, x, y1), fill=CYAN + (a,), width=w)
    d.line((x, y0, x, y1), fill=CYAN + (255,), width=2)

def ruler(d, x0, x1, y, t0=9.80, t1=10.10, step=0.01, label_every=5):
    """photo-finish time scale: fine ticks, mono labels every 0.05"""
    n = int(round((t1 - t0) / step))
    d.line((x0, y, x1, y), fill=ICE + (120,), width=1)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; big = i % label_every == 0
        d.line((x, y - (16 if big else 7), x, y), fill=ICE + (200 if big else 110,), width=1)
        if big: d.text((x - 26, y + 10), f"{t0 + i * step:.2f}", font=M(20), fill=MUTE)
    return lambda t: x0 + (x1 - x0) * (t - t0) / (t1 - t0)

def timeline(d, x0, x1, y, marks, y0=2025.0, y1=2028.6):
    """the ban clock: amber hairline from suspension to trials, markers with mono labels"""
    X = lambda v: x0 + (x1 - x0) * (v - y0) / (y1 - y0)
    d.line((x0, y, x1, y), fill=ICE + (90,), width=2)
    for yr in range(2025, 2029):
        d.line((X(yr), y - 10, X(yr), y + 10), fill=ICE + (140,), width=1)
        d.text((X(yr) - 30, y + 18), str(yr), font=M(22), fill=MUTE)
    for v, label, col, up in marks:
        x = X(v); d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=col)
        ty = y - 74 if up else y + 54
        d.line((x, y, x, ty + (30 if up else 0)), fill=col + (160,), width=1)
        d.text((x - 6, ty), label, font=M(22, True), fill=col)
    return X

def credit(d, text, W=1920, H=1080):
    d.text((W - 40 - d.textlength(text, font=M(18)), H - 40), text, font=M(18), fill=MUTE)
