"""Bobby Kersee identity "THE ROSTER" (23 Dec 2026). A coach who is also the manager and the family: he holds the clipboard.
Story: the medals on one side, the names that walk off his roster on the other (Bailey 85, Flo-Jo 88, Devers 01, Mu 25).
TRACK BRICK = the colour of a red-oxide track surface: departures, accusations, the roster strike-through.
CHALK = lane-line white for his records and medals. Figures and labels in Martian Mono (sentence case, no tracked caps).
Headlines and other people's words: Instrument Serif (Regular / Italic), calm and big. Scrims are warm charcoal.
Signature kind: the roster card, his athletes as rows that get struck through one by one with the year they left.
No pills, glass boxes, stamps, highlighted numbers, Inter/Anton/Bebas or tracked caps."""
from PIL import Image, ImageFont, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
SODIUM = (232, 226, 212)    # chalk: lane-line white, his records
STEEL = (201, 92, 62)       # track brick: departures, accusations
CREAM = (240, 236, 228)
GRAPH = (16, 13, 12)        # warm charcoal scrims
MUTE = (150, 142, 134)
GREEN, RED = SODIUM, STEEL  # aliases for code shared with older kinds
_fc = {}
def M(sz, wght=500, wdth=100):
    """Martian Mono variable: weight by named instance"""
    nm = b"Regular" if wght <= 450 else b"Medium" if wght <= 550 else b"SemiBold"
    k = ("M", int(sz), nm)
    if k not in _fc:
        f = ImageFont.truetype(F + "MartianMono[wdth,wght].ttf", int(sz)); f.set_variation_by_name(nm); _fc[k] = f
    return _fc[k]
def I(sz, italic=False):
    k = ("I", int(sz), italic)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("InstrumentSerif-Italic.ttf" if italic else "InstrumentSerif-Regular.ttf"), int(sz))
    return _fc[k]
def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))
def grade(im, sat=0.95, con=1.08, bright=1.0, vig=0.30, warm=0.05):
    """crisp modern grade: neutral shadows, slightly warm highlights, no grain"""
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    lum = a.mean(2, keepdims=True) / 255
    a = a + (1 - lum) * np.array([-6, -1, 8]) * warm * 25 + lum * np.array([8, 4, -4]) * warm * 12
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
