"""Patrick Henner identity "THE INBOX" (16 Dec 2026).
Story: an anonymous email with screenshots, a records request that came back empty, a coach allowed to retire quietly.
Graphic language: the paper trail. Newsreader (newsroom serif, display optical size) for quotes and headlines, Martian Mono
(condensed, sentence case, never tracked caps) for email headers, timestamps and file lines. Palette: Georgia red used only
as a redaction/marker colour, bone paper, ink. Motifs: a red marker bar that wipes under key words, a black redaction bar,
paper sheets that slide up over darkened footage. No pills, glass boxes or yellow numbers."""
from PIL import ImageFont
F = "/home/user/YouTube-/tools/fonts/"
RED = (186, 12, 47)        # Georgia red, marker/redaction only
PAPER = (236, 231, 220)    # bone paper
STEEL = (170, 176, 182)    # mono metadata on footage
WHITE = (246, 244, 239); INK = (12, 11, 11); MUTE = (128, 122, 114)
_fc = {}
def N(sz, wght=500):
    """Newsreader display serif"""
    k = ("N", int(sz), int(wght))
    if k not in _fc:
        f = ImageFont.truetype(F + "Newsreader-VF.ttf", int(sz)); f.set_variation_by_axes([wght, 72]); _fc[k] = f
    return _fc[k]
def M(sz, wght=450, wdth=88):
    """Martian Mono, condensed"""
    k = ("M", int(sz), int(wght), int(wdth))
    if k not in _fc:
        f = ImageFont.truetype(F + "MartianMono[wdth,wght].ttf", int(sz)); f.set_variation_by_axes([wght, wdth]); _fc[k] = f
    return _fc[k]
