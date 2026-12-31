"""Asafa Powell identity "TWO CLOCKS" (22 Dec 2026). The fastest man on the summer circuit who never won a 100m title.
Story: every summer night he ran 9.7s under the lights; every championship final the board read 3rd, 5th, DNS.
SUMMER CLOCK = sodium amber (stadium night lights): his fast times, records, the circuit. Figures in IBM Plex Mono.
FINALS BOARD = cold steel blue: championship results, a "finals ledger" strip that fills in final by final (DQ, 5, DNS, 3, 5, 3, DNS, 8, 7).
Headlines and other people's words: Fraunces (SemiBold / Italic), calm and big. Labels: Plex Mono, sentence case.
Scrims are night graphite. No pills, glass boxes, stamps, highlighted numbers, Inter/Anton/Bebas or tracked caps."""
from PIL import Image, ImageFont, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
SODIUM = (240, 162, 74)     # summer clock: his fast times
STEEL = (128, 170, 210)     # finals board: championship results
CREAM = (238, 232, 220)
GRAPH = (11, 13, 17)        # night graphite scrims
MUTE = (140, 146, 156)
GREEN, RED = SODIUM, STEEL  # aliases for code shared with older kinds
_fc = {}
def M(sz, wght=500, wdth=100):
    """IBM Plex Mono: <=450 Regular, <=550 Medium, else SemiBold"""
    fn = "IBMPlexMono-Regular.ttf" if wght <= 450 else "IBMPlexMono-Medium.ttf" if wght <= 550 else "IBMPlexMono-SemiBold.ttf"
    k = ("M", int(sz), fn)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + fn, int(sz))
    return _fc[k]
def I(sz, italic=False):
    k = ("I", int(sz), italic)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("Fraunces-Italic.ttf" if italic else "Fraunces-SemiBold.ttf"), int(sz))
    return _fc[k]
def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))
def grade(im, sat=0.95, con=1.08, bright=1.0, vig=0.30, warm=0.05):
    """crisp night grade: cool shadows, warm sodium highlights, no grain"""
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    lum = a.mean(2, keepdims=True) / 255
    a = a + (1 - lum) * np.array([-6, -1, 8]) * warm * 25 + lum * np.array([8, 4, -4]) * warm * 12
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
