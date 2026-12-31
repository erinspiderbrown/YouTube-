"""Going Broke identity "THE PAY STUB" (17 Dec 2026).
Story: champions who win and still go home in debt; money that gets cut before it lands.
Graphic language: receipts and pay stubs. Fraunces (soft old-style serif, semibold) for numbers, quotes and headlines,
IBM Plex Mono for line items, dates and sources. Palette: thermal receipt paper, ink, deduction red (only for money
taken away), ledger green (only for money that actually arrived). Motifs: a receipt that prints down line by line, red
strike-throughs on deductions, a running balance, zig-zag torn paper edges. No pills, glass boxes or yellow numbers."""
from PIL import ImageFont
F = "/home/user/YouTube-/tools/fonts/"
RED = (196, 36, 40)        # deductions only
GREEN = (38, 120, 84)      # money that arrived
PAPER = (241, 237, 226)    # thermal receipt paper
STEEL = (178, 182, 186)    # mono metadata on footage
WHITE = (246, 244, 239); INK = (16, 15, 14); MUTE = (120, 116, 108)
_fc = {}
def N(sz, wght=600):
    """Fraunces serif (SemiBold; wght<500 -> Italic for soft quotes)"""
    k = ("N", int(sz), wght >= 500)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("Fraunces-SemiBold.ttf" if wght >= 500 else "Fraunces-Italic.ttf"), int(sz))
    return _fc[k]
def M(sz, wght=450, wdth=None):
    """IBM Plex Mono"""
    k = ("M", int(sz), wght)
    fn = "IBMPlexMono-SemiBold.ttf" if wght >= 600 else "IBMPlexMono-Medium.ttf" if wght >= 500 else "IBMPlexMono-Regular.ttf"
    if k not in _fc: _fc[k] = ImageFont.truetype(F + fn, int(sz))
    return _fc[k]
