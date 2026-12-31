"""Police-tape look: real pages, real photos, objects from his life. Added type is small, plain and white, and only fades."""
import sys
sys.path.insert(0, "/home/user/YouTube-/tools")
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import modern as K
W, H = 1920, 1080
D = "/usr/share/fonts/truetype/liberation/LiberationSans-"
WHITE = (255, 255, 255); X, BASE = 110, 985
def io(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def life(t, dur, a=.5, b=.5): return min(io(t / a), io((dur - t) / b))
@lru_cache(60)
def font(sz, bold=0): return ImageFont.truetype(D + ("Bold" if bold else "Regular") + ".ttf", sz)
def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def shade(lay, a):
    """Soft black halo so white type reads on bright footage, then the overall fade."""
    m = lay.getchannel("A").resize((W // 4, H // 4)); s = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(9)).resize((W, H)).point(lambda v: int(min(255, v * 1.15) * .72))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out.putalpha(s); out.alpha_composite(lay)
    if a < .999: out.putalpha(out.getchannel("A").point(lambda v: int(v * max(0, a))))
    return out
def stack(t, dur, rows):
    """rows bottom-up on one left margin: (text, size, bold, opacity)."""
    lay = blank(); d = ImageDraw.Draw(lay); y = BASE
    for txt, sz, b, op in rows:
        if not txt: continue
        d.text((X, y), txt, font=font(sz, b), fill=WHITE + (int(255 * op),), anchor="ls"); y -= int(sz * 1.02) + 14
    return shade(lay, life(t, dur))
def source(t, dur, text):
    if not text: return blank()
    lay = blank(); ImageDraw.Draw(lay).text((W - 60, 1048), text, font=font(21), fill=WHITE + (205,), anchor="rs"); return shade(lay, life(t, dur))
def iname(t, dur, nm, role="", where=""): return stack(t, dur, [(role, 30, 0, .9), (nm, 46, 1, 1)])
def tname(t, dur, nm, role="", where=""):
    lay = blank(); d = ImageDraw.Draw(lay); x_, an = (1810, "rs") if where == "R" else (X, "ls"); y_ = 836; d.text((x_, y_), nm, font=font(42, 1), fill=WHITE + (255,), anchor=an); d.text((x_, y_ + 42), role, font=font(27), fill=WHITE + (230,), anchor=an); return shade(lay, life(t, dur))
def fact(t, dur, head, sub=""): return stack(t, dur, [(sub, 30, 0, .9), (head, 62, 1, 1)])
def note(t, dur, text):
    lay = blank(); ImageDraw.Draw(lay).text((X, 100), text, font=font(24), fill=WHITE + (215,), anchor="ls"); return shade(lay, life(t, dur, .3, .3))
@lru_cache(40)
def plate(hw, cy):
    """Soft dark falloff behind a subtitle line (no box edge)."""
    m = Image.new("L", (W // 8, H // 8)); ImageDraw.Draw(m).rounded_rectangle(((960 - hw) // 8, (cy - 34) // 8, (960 + hw) // 8, (cy + 34) // 8), 5, fill=165)
    return m.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BICUBIC)
def subs(t, dur, words, size=42, y=975):
    if not words: return blank()
    lines, cur = [], []
    for w in words:
        cur.append(w); n = sum(len(x[0]) + 1 for x in cur)
        if n >= 46 or (len(w[0]) > 3 and w[0][-1] in ".?!") or (w[0].endswith((".", "?", "!", ",")) and n >= 22): lines.append(cur); cur = []
    if cur: lines.append(cur)
    act = None
    for i, ln in enumerate(lines):
        nx = lines[i + 1][0][1] if i + 1 < len(lines) else 1e9
        if ln[0][1] - .12 <= t < min(ln[-1][2] + .7, nx - .12): act = ln
    if act is None: return blank()
    lay = blank(); ImageDraw.Draw(lay).text((960, y), " ".join(w[0] for w in act), font=font(size, 1), fill=WHITE + (255,), anchor="ms")
    txt = " ".join(w[0] for w in act); hw = int(font(size, 1).getlength(txt) / 2) + 40
    out = blank(); out.putalpha(plate(hw, y - size // 3)); out.alpha_composite(shade(lay, 1)); return out
K.source = source
K.KINDS.update(source=source, iname=iname, name=iname, tname=tname, fact=fact, subs=subs, note=note)
