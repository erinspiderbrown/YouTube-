"""Trackflation identity "THE INDEX" (21 Dec 2026). High school times are inflating like prices.
Story: times dropped so fast since 2019 that they read like a market crash; the video audits why (spikes, training,
money, drugs, no testing). The look is a market terminal / inflation report:
TICKER = times set like quotes: Martian Mono figures, a down-arrow and a delta in signal green (faster = "inflation"),
         thin scrolling ticker rails, a live index line that keeps dipping.
LEDGER = the drug section turns the same grid into a sanctions ledger: case rows, substance, ban, set in alarm red.
Headlines and other people's words: Instrument Serif (big, calm). Labels: Martian Mono, sentence case, small.
Scrims are warm graphite, not black glass. No pills, glass boxes, yellow highlighted numbers, stamps,
Inter/Anton/Bebas or tracked caps."""
from PIL import Image, ImageFont, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
GREEN = (62, 207, 132)      # signal green: faster / the index dropping
RED = (240, 82, 72)         # alarm red: bans, positives (ledger only)
CREAM = (239, 231, 214)     # main type
GRAPH = (16, 17, 19)        # warm graphite scrims
MUTE = (142, 146, 152)
_fc = {}
def M(sz, wght=500, wdth=100):
    """Martian Mono (variable: wdth, wght)"""
    k = ("M", sz, wght, wdth)
    if k not in _fc:
        f = ImageFont.truetype(F + "MartianMono[wdth,wght].ttf", int(sz))
        try:
            vals = []
            for a in f.get_variation_axes():
                nm = a.get("name", b""); nm = nm.decode() if isinstance(nm, bytes) else str(nm)
                if "eight" in nm: vals.append(max(a["minimum"], min(a["maximum"], wght)))
                elif "idth" in nm: vals.append(max(a["minimum"], min(a["maximum"], wdth)))
                else: vals.append(a.get("default", a["minimum"]))
            f.set_variation_by_axes(vals)
        except Exception: pass
        _fc[k] = f
    return _fc[k]
def I(sz, italic=False):
    k = ("I", sz, italic)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("InstrumentSerif-Italic.ttf" if italic else "InstrumentSerif-Regular.ttf"), int(sz))
    return _fc[k]

def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))

def grade(im, sat=0.92, con=1.08, bright=1.0, vig=0.30, teal=0.05):
    """crisp modern grade: slightly teal shadows, neutral-warm highlights, no grain"""
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    lum = a.mean(2, keepdims=True) / 255
    a = a + (1 - lum) * np.array([-8, 4, 8]) * teal * 25 + lum * np.array([5, 3, -2]) * teal * 12
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
