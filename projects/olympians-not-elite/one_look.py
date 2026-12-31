"""Olympians identity "THE HEAT SHEET" (18 Dec 2026).
Story: the host audits who actually belongs at the Olympics, using the results themselves.
Graphic language: official results printouts (heat sheets, start lists, rulebook pages) that get marked up by hand.
The official record is printed in mono on warm paper or as plain white type on a dark stadium-night frame; the host's
verdict lands on top in red pencil (circles, strike-throughs, margin notes, gap brackets).
Type: Fraunces (headlines, big times, quotes; italic for other people's words) + IBM Plex Mono (results rows, lanes,
labels, sources). Palette: stadium-night graphite, paper cream, ink, red pencil (only for the host's markup),
slate blue (only for the official record: standards, rules, "Q"). No pills, glass boxes, yellow numbers or tracked caps."""
from PIL import ImageFont
F = "/home/user/YouTube-/tools/fonts/"
COBALT = (118, 150, 196)     # the official record (standards, rules)
AUDIT = (214, 58, 44)        # red pencil: the host's markup
DECK = (16, 18, 22)          # stadium-night card
CHALK = (239, 235, 225)      # paper
STEEL = (168, 172, 178)
WHITE = (247, 245, 240); INK = (14, 14, 16); MUTE = (112, 112, 116)
_fc = {}
def S(sz, italic=False):
    """Fraunces SemiBold / Italic"""
    k = ("S", int(sz), italic)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("Fraunces-Italic.ttf" if italic else "Fraunces-SemiBold.ttf"), int(sz))
    return _fc[k]
def M(sz, wght=420):
    """IBM Plex Mono (Regular / Medium / SemiBold by weight)"""
    k = ("M", int(sz), wght)
    if k not in _fc:
        fn = "IBMPlexMono-Regular.ttf" if wght < 480 else "IBMPlexMono-Medium.ttf" if wght < 580 else "IBMPlexMono-SemiBold.ttf"
        _fc[k] = ImageFont.truetype(F + fn, int(sz))
    return _fc[k]
