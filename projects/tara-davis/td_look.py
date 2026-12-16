"""Tara Davis-Woodhall identity "THE BOARD" (16 Dec 2026).
Story: a long jumper who acts bigger than the sport, and the foul that took her title. Graphic language: the long-jump
takeoff board and measuring tape. Schibsted Grotesk (heavy) for numbers and labels, Fraunces italic for quotes.
Palette: foul-flag red (the plasticine), runway sand, board white, on dark footage scrims. A measuring-tape tick ruler
is the recurring motif (under numbers, chapter cards, lower thirds). No boxes, pills, glass panels or tracked caps."""
from PIL import ImageFont
F = "/home/user/YouTube-/tools/fonts/"
TRACK = (222, 52, 44)      # foul red (kept the name TRACK so the template code reads the same)
SCREEN = (226, 200, 156)   # runway sand
WHITE = (247, 245, 238); INK = (8, 7, 6); MUTE = (150, 140, 126)
_fc = {}
def B(sz, wght=700, wdth=100, opsz=None):
    k = ("S", int(sz), int(wght))
    if k not in _fc:
        f = ImageFont.truetype(F + "SchibstedGrotesk-VF.ttf", int(sz)); f.set_variation_by_axes([max(400, min(900, wght + 100 if wght >= 700 else wght))]); _fc[k] = f
    return _fc[k]
def Q(sz, italic=True):
    k = ("Q", int(sz))
    if k not in _fc: _fc[k] = ImageFont.truetype(F + "Fraunces-Italic.ttf", int(sz))
    return _fc[k]
