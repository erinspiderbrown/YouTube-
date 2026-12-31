"""Olympic billions identity "THE VAULT LEDGER" (19 Dec 2026).
Story: follow the Olympic money, from broadcast and sponsor checks into the IOC's vault and out to everyone but the
athletes, and why nobody owes them a cut of an amateur meet they enter on purpose.
Graphic language: bank paper. Money is shown as ledger lines, wire slips and statements printed on banknote-cream paper
(fine guilloche hatch) or as plain type on a dark vault-green frame. Amounts that land in someone's account are printed in
foil gold; the official record (rules, Charter, standards) in banknote green. The host's verdict is the gold pen.
Type: Newsreader (headlines, big amounts) + Instrument Serif Italic (other people's words) + Martian Mono (ledger rows,
labels, sources). Palette: vault green-black, banknote cream, ink, banknote green, foil gold.
No pills, glass boxes, yellow highlighted numbers, red stamps or tracked caps."""
from PIL import ImageFont
F = "/home/user/YouTube-/tools/fonts/"
COBALT = (104, 156, 124)     # banknote green: the official record (Charter, rules, IOC's own numbers)
AUDIT = (222, 178, 84)       # foil gold: money landing in an account / the host's pen
DECK = (11, 19, 15)          # vault card
CHALK = (234, 230, 214)      # banknote paper
STEEL = (160, 170, 162)
WHITE = (246, 244, 236); INK = (16, 20, 17); MUTE = (108, 116, 110)
_fc = {}
def S(sz, italic=False):
    """Newsreader (variable, set to SemiBold) / Instrument Serif Italic for quotes"""
    k = ("S", int(sz), italic)
    if k not in _fc:
        if italic: _fc[k] = ImageFont.truetype(F + "InstrumentSerif-Italic.ttf", int(sz * 1.08))
        else:
            f = ImageFont.truetype(F + "Newsreader-VF.ttf", int(sz))
            try: f.set_variation_by_axes([600, min(72, max(6, sz / 2))])
            except Exception:
                try: f.set_variation_by_name("SemiBold")
                except Exception: pass
            _fc[k] = f
    return _fc[k]
def M(sz, wght=420):
    """Martian Mono (variable width/weight; a touch condensed so ledger rows fit)"""
    k = ("M", int(sz), wght)
    if k not in _fc:
        f = ImageFont.truetype(F + "MartianMono[wdth,wght].ttf", int(sz * 0.86))
        try: f.set_variation_by_axes([max(100, min(800, wght)), 87.5])
        except Exception: pass
        _fc[k] = f
    return _fc[k]
