"""Athlos identity "THE PITCH DECK" (18 Dec 2026).
Story: a venture-capital founder sells women's track like a startup; the host audits the pitch against what happened.
Graphic language: an investor deck that gets marked up. Ohanian's own claims appear as clean deck slides (slide counter,
cobalt accent); the reality check lands on top as an audit mark (vermilion rule / strike / margin note).
Type: Instrument Serif (headlines, quotes, big numbers; italic for his words) + Martian Mono (slide counters, labels,
sources). Palette: graphite deck, chalk white, cobalt (only for claims made BY Athlos/Ohanian), vermilion (only for
the audit: what actually happened). No pills, glass boxes, yellow numbers or tracked caps."""
from PIL import ImageFont
F = "/home/user/YouTube-/tools/fonts/"
COBALT = (64, 96, 255)      # his claims
AUDIT = (232, 69, 44)       # the reality check
DECK = (14, 15, 18)         # slide background
CHALK = (242, 241, 236)
STEEL = (170, 176, 186)
WHITE = (246, 245, 241); INK = (10, 10, 12); MUTE = (118, 122, 130)
_fc = {}
def S(sz, italic=False):
    """Instrument Serif (regular / italic)"""
    k = ("S", int(sz), italic)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("InstrumentSerif-Italic.ttf" if italic else "InstrumentSerif-Regular.ttf"), int(sz))
    return _fc[k]
def M(sz, wght=420):
    """Martian Mono variable (narrow width for labels)"""
    k = ("M", int(sz), wght)
    if k not in _fc:
        f = ImageFont.truetype(F + "MartianMono[wdth,wght].ttf", int(sz))
        try: f.set_variation_by_axes([wght, 88])
        except Exception: pass
        _fc[k] = f
    return _fc[k]
