"""Jamaica failed tests identity v2 "PRESS" (15 Dec 2026). User rejected v1 (orange accent, mono caps, serif-on-slate:
"looks too much like Claude made"). v2 is built like premium print journalism / a streaming sports doc:
graphics sit ON the footage (never flat coloured slates), neutral black and white only, no accent colour, no boxes, no pills,
no tracked caps. Real documents (CAS awards, newspaper pages) are the graphic language: paper pages with depth, the
rest of the page dims to leave one sentence lit. Type: Schibsted Grotesk (a newspaper-house grotesk, sentence case,
tight) + Newsreader (text serif for quotes and document excerpts)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
INK = (8, 8, 9); WHITE = (255, 255, 255); PAPER = (243, 241, 236); GREY = (176, 176, 172); DARK = (120, 120, 118)
W, H = 1920, 1080
_fc = {}
def _vf(name, sz, axes):
    k = (name, int(sz), tuple(axes))
    if k not in _fc:
        f = ImageFont.truetype(F + name, int(sz)); f.set_variation_by_axes(list(axes)); _fc[k] = f
    return _fc[k]
def G(sz, wt=500): return _vf("SchibstedGrotesk-VF.ttf", sz, [wt])
def S(sz, wt=400, opsz=None): return _vf("Newsreader-VF.ttf", sz, [wt, opsz or max(6, min(72, sz * 0.75))])

def fill(im):
    im = im.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def grade(im):
    """clean neutral grade: gentle contrast, slightly lowered saturation, crisp"""
    a = np.asarray(fill(im)).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.08 + 0.5, 0, 1)
    s = a.mean(2, keepdims=True); a = s + (a - s) * 0.88
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 50, 2))

def bw(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    l = a @ np.array([0.3, 0.59, 0.11]); l = np.clip((l - 128) * 1.12 + 128, 0, 255)
    return Image.fromarray(np.repeat(l[..., None], 3, 2).astype(np.uint8))

def text_shadow(layer, radius=14, alpha=150):
    """soft drop shadow under everything drawn on an RGBA layer"""
    a = layer.getchannel("A").filter(ImageFilter.GaussianBlur(radius)).point(lambda v: int(v * alpha / 255))
    sh = Image.new("RGBA", layer.size, INK + (0,)); sh.putalpha(a)
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, 4)); out.alpha_composite(layer)
    return out
