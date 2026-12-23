"""Hunter Woodhall identity "THE SPEC SHEET" (23 Dec 2026). The story is measurement: 1 cm over the height limit, a foam block,
a 45.70 nobody ratified, a 42-second claim. So the video looks like an engineering spec sheet for a carbon blade.
CARBON = cool graphite scrims. BONE = text. LIME = the measured record (times, results, what the tape says).
CORAL = contradictions (what he said vs what happened, DQs, withdrawals).
Headlines: Bricolage Grotesque (condensed width, semibold). His and others' words: Fraunces Italic. Figures/labels: IBM Plex Mono,
sentence case. Signature kinds: the TAPE (a millimetre measuring tape slides to a value) and CLAIM / RECORD rows.
No pills, glass boxes, stamps, highlighted numbers, Inter/Anton/Bebas or tracked caps."""
from PIL import Image, ImageFont, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
LIME = (206, 242, 92)
CORAL = (255, 112, 88)
BONE = (238, 233, 223)
CARBON = (11, 13, 15)
MUTE = (142, 148, 152)
# aliases used by shared kind code
SODIUM, STEEL, CREAM, GRAPH, GREEN, RED = LIME, CORAL, BONE, CARBON, LIME, CORAL
_fc = {}
def M(sz, wght=500, wdth=100):
    """IBM Plex Mono"""
    fn = "IBMPlexMono-Regular.ttf" if wght <= 450 else "IBMPlexMono-Medium.ttf" if wght <= 550 else "IBMPlexMono-SemiBold.ttf"
    k = ("M", int(sz), fn)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + fn, int(sz))
    return _fc[k]
def I(sz, italic=False):
    """headline: Bricolage Grotesque semibold, slightly condensed; italic=True -> Fraunces Italic for spoken words"""
    k = ("I", int(sz), italic)
    if k not in _fc:
        if italic: _fc[k] = ImageFont.truetype(F + "Fraunces-Italic.ttf", int(sz))
        else:
            f = ImageFont.truetype(F + "BricolageGrotesque[opsz,wdth,wght].ttf", int(sz))
            try:
                ax = {a["name"]: a for a in f.get_variation_axes()}
                vals = []
                for a in f.get_variation_axes():
                    nm = a["name"].lower() if isinstance(a["name"], str) else a["name"].decode().lower()
                    vals.append(600 if "weight" in nm else 88 if "width" in nm else min(a["maximum"], max(a["minimum"], 96)))
                f.set_variation_by_axes(vals)
            except Exception: pass
            _fc[k] = f
    return _fc[k]
def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))
def grade(im, sat=0.92, con=1.10, bright=1.0, vig=0.32, cool=0.05):
    """crisp modern grade, cool shadows (carbon), neutral highlights, no grain"""
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    lum = a.mean(2, keepdims=True) / 255
    a = a + (1 - lum) * np.array([-5, 0, 7]) * cool * 25 + lum * np.array([3, 3, 0]) * cool * 10
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
