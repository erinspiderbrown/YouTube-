"""Obadele Thompson identity "TAILWIND & PLAQUE" (21 Dec 2026). Legend framing, hype him up.
Story: a 20-year-old ran 9.69 with a tailwind, twelve years before anyone matched it, then gave his country its only Olympic medal.
Two surfaces:
TAILWIND = thin gold motion streaks that sweep left -> right (the wind behind him), deep ultramarine scrims instead of black.
PLAQUE   = hall-of-fame numerals: big Newsreader display serif figures, set like an engraved plaque, gold hairline rules.
Labels: Space Grotesk (sentence case, no tracking). Other people's words: Newsreader light.
No pills, glass boxes, yellow highlighted numbers, stamps, Inter/Anton/Bebas or tracked caps."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
GOLD = (242, 193, 78)       # medal gold: hairlines, streaks, one key figure
BRONZE = (205, 127, 50)     # the medal itself, used once
ULTRA = (8, 22, 74)         # deep ultramarine (scrims)
INK = (6, 10, 24); ICE = (240, 242, 246); MUTE = (150, 160, 182)
_fc = {}
def S(sz, wght=600):
    k = ("S", sz, wght)
    if k not in _fc:
        f = ImageFont.truetype(F + "SpaceGrotesk[wght].ttf", int(sz))
        try: f.set_variation_by_axes([wght])
        except Exception: pass
        _fc[k] = f
    return _fc[k]
def N(sz, wght=500, opsz=72):
    k = ("N", sz, wght, opsz)
    if k not in _fc:
        f = ImageFont.truetype(F + "Newsreader-VF.ttf", int(sz))
        try:
            axes = f.get_variation_axes(); vals = []
            for a in axes:
                nm = a.get("name", b"")
                nm = nm.decode() if isinstance(nm, bytes) else str(nm)
                if "eight" in nm: vals.append(max(a["minimum"], min(a["maximum"], wght)))
                elif "ptical" in nm or "opsz" in nm: vals.append(max(a["minimum"], min(a["maximum"], opsz)))
                else: vals.append(a.get("default", a["minimum"]))
            f.set_variation_by_axes(vals)
        except Exception: pass
        _fc[k] = f
    return _fc[k]

def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))

def grade(im, sat=0.95, con=1.08, bright=1.0, vig=0.32, cool=0.05):
    """crisp modern grade: blue-leaning shadows, warm highlights, no grain"""
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    lum = a.mean(2, keepdims=True) / 255
    a = a + (1 - lum) * np.array([-10, -2, 14]) * cool * 25 + lum * np.array([6, 3, -4]) * cool * 12
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
