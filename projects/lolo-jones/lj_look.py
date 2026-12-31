"""Lolo Jones identity "FLASHBULB vs SCOREBOARD" (20 Dec 2026).
Story: one of the most overrated athletes ever. The fame was printed on magazine covers; the results were printed on a
stadium results board. The video keeps cutting between those two surfaces.
HYPE = flashbulb glamour: Playfair Display Black Italic headlines, champagne gold hairlines, white camera-flash blooms.
RESULTS = the cold board: amber dot-matrix (round LEDs on black) in Martian Mono, no glow beyond the LEDs themselves.
Other people's words: Instrument Serif Italic. Labels/sources: Martian Mono small, sentence case.
No pills, glass boxes, yellow highlighted numbers, red stamps or tracked caps."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
GOLD = (214, 184, 128)      # champagne: the hype
AMBER = (255, 168, 38)      # results board LEDs
AMBER_OFF = (38, 24, 10)    # unlit LED
RED = (214, 52, 44)         # the verdict (used once per scene, never as a box)
BLACK = (8, 8, 9); CREAM = (244, 238, 226); MUTE = (150, 144, 134)
_fc = {}
def P(sz, italic=True):
    k = ("P", sz, italic)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + ("PlayfairDisplay-BlackItalic.ttf" if italic else "PlayfairDisplay-Black.ttf"), int(sz))
    return _fc[k]
def Q(sz):
    k = ("Q", sz)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + "InstrumentSerif-Italic.ttf", int(sz))
    return _fc[k]
def M(sz, wght=420):
    k = ("M", sz, wght)
    if k not in _fc:
        f = ImageFont.truetype(F + "MartianMono[wdth,wght].ttf", int(sz))
        try: f.set_variation_by_axes([wght, 100])
        except Exception: pass
        _fc[k] = f
    return _fc[k]

def cover(img, W=1920, H=1080, fx=0.5, fy=0.4):
    im = img.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))

def grade(im, sat=1.0, con=1.06, bright=1.0, vig=0.35):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Brightness(im).enhance(bright)
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - vig * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def flash(im, cx, cy, r, strength=1.0):
    """camera-flash bloom: white core + soft falloff + faint 4-point star"""
    W, H = im.size; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    g = np.exp(-d ** 2 * 3.0) + 0.35 * np.exp(-d * 1.2)
    star = (np.exp(-np.abs(yy - cy) / 3.0) * np.exp(-np.abs(xx - cx) / (r * 1.6)) +
            np.exp(-np.abs(xx - cx) / 3.0) * np.exp(-np.abs(yy - cy) / (r * 1.1))) * 0.55
    add = np.clip((g + star) * strength, 0, 1.6)[..., None] * np.array([255, 250, 240], np.float32)
    a = np.asarray(im).astype(np.float32); a = 255 - (255 - a) * (1 - np.clip(add / 255, 0, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def dot_text(text, font, pitch=9, lit=AMBER, off=AMBER_OFF, cols=None, pad=1):
    """render text as a dot-matrix LED panel. Returns RGBA image."""
    tmp = Image.new("L", (10, 10)); bb = ImageDraw.Draw(tmp).textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    gw = cols or (w // pitch + 2 * pad + 1); gh = h // pitch + 2 * pad + 1
    m = Image.new("L", (gw * pitch, gh * pitch), 0)
    ImageDraw.Draw(m).text((pad * pitch - bb[0], pad * pitch - bb[1]), text, font=font, fill=255)
    small = np.asarray(m.resize((gw, gh), Image.BOX)) > 90
    out = Image.new("RGBA", (gw * pitch, gh * pitch), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    rr = pitch * 0.38
    for j in range(gh):
        for i in range(gw):
            cx, cy = i * pitch + pitch / 2, j * pitch + pitch / 2
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(lit if small[j, i] else off) + (255,))
    glow = out.filter(ImageFilter.GaussianBlur(pitch * 0.6))
    base = Image.new("RGBA", out.size, (0, 0, 0, 0)); base.alpha_composite(glow); base.alpha_composite(out)
    return base

def hairline(d, x0, y, x1, col=GOLD, w=2):
    d.line((x0, y, x1, y), fill=col, width=w)

def credit(d, text, W=1920, H=1080):
    f = M(17, 360); bb = d.textbbox((0, 0), text, font=f)
    d.text((W - 36 - (bb[2] - bb[0]), H - 34 - (bb[3] - bb[1])), text, font=f, fill=(200, 196, 188))

# ---- compat names for the kinds module (copied from the vault-ledger kinds, restyled)
COBALT = AMBER; AUDIT = GOLD; DECK = (10, 9, 8); CHALK = CREAM; STEEL = (176, 168, 156)
WHITE = (247, 243, 236); INK = (8, 8, 9)
def S(sz, italic=False):
    """headlines: Playfair Display Black Italic; italic=True -> Instrument Serif Italic (other people's words)"""
    return Q(int(sz * 1.12)) if italic else P(int(sz * 0.92))
