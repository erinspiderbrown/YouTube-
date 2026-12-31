"""Quincy Hall identity "THE DRIFT" (24 Dec 2026). The story is a slide: 43.40 Olympic gold back toward 46.82, the time he ran
as a high-school senior in Raytown. So the video lives on one time scale that his races keep drifting along, under a dusk-ranch
grade (he's the horses-and-dogs country dude from Kansas City).
DUSK = deep night-blue scrims. WHEAT = text. GOLD = the peak (the gold, 43.40, what he did right; his gold grill).
RUST = the slide (slow times, pull-outs, contradictions, injuries). Headlines: Schibsted Grotesk bold. His and others' words:
Instrument Serif Italic. Figures and labels: Martian Mono (condensed), sentence case.
Signature kinds: the DRIFT (a fence-line time scale; races drop on it as posts) and WORD / RECORD rows.
No pills, glass boxes, stamps, highlighted numbers, Inter/Anton/Bebas or tracked caps."""
from PIL import Image, ImageFont, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
GOLD = (238, 188, 82)
RUST = (222, 104, 66)
WHEAT = (240, 231, 210)
DUSK = (12, 14, 24)
MUTE = (154, 150, 140)
# aliases used by shared kind code
SODIUM, STEEL, CREAM, GRAPH, GREEN, RED, LIME, CORAL = GOLD, RUST, WHEAT, DUSK, GOLD, RUST, GOLD, RUST
_fc = {}
def M(sz, wght=500, wdth=88):
    """Martian Mono, condensed"""
    k = ("M", int(sz), int(wght), int(wdth))
    if k not in _fc:
        f = ImageFont.truetype(F + "MartianMono[wdth,wght].ttf", int(sz))
        f.set_variation_by_axes([max(100, min(800, wght)), max(75, min(112, wdth))]); _fc[k] = f
    return _fc[k]
def I(sz, italic=False, wght=700):
    """headline: Schibsted Grotesk bold; italic=True -> Instrument Serif Italic for spoken words"""
    k = ("I", int(sz), italic, wght)
    if k not in _fc:
        if italic: _fc[k] = ImageFont.truetype(F + "InstrumentSerif-Italic.ttf", int(sz))
        else:
            f = ImageFont.truetype(F + "SchibstedGrotesk-VF.ttf", int(sz)); f.set_variation_by_axes([wght]); _fc[k] = f
    return _fc[k]
def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))
def grade(im, sat=0.95, con=1.10, bright=1.0, vig=0.30, warm=0.05):
    """crisp modern dusk grade: blue shadows, warm wheat highlights, no grain"""
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    lum = a.mean(2, keepdims=True) / 255
    a = a + (1 - lum) * np.array([-4, -1, 8]) * warm * 25 + lum * np.array([7, 4, -3]) * warm * 14
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
