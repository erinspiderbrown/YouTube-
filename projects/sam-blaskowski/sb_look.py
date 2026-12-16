"""Sam Blaskowski identity "TIMESTAMP" (16 Dec 2026).
Story: his fame was a race time (9.89), his fall was a phone timestamp (a Snap from high school).
Graphic language: the two kinds of time. Race clock numerals (Bricolage Grotesque, condensed width, heavy) in
track red, and phone-screen timestamps (Bricolage, normal width, small, sentence case) in cold screen blue-white.
Quotes in Instrument Serif italic. Graphics sit ON the footage; no boxes, pills, glass panels or tracked caps.
Vertical phone footage floats as a real object (rounded screen, soft shadow, slight 3D tilt) over its own blurred, dimmed copy."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
W, H = 1920, 1080
TRACK = (214, 72, 52); SCREEN = (214, 230, 255); WHITE = (250, 250, 248); INK = (6, 7, 10); MUTE = (150, 158, 172)
_fc = {}
def _vf(name, sz, axes=None):
    k = (name, int(sz), tuple(axes or ()))
    if k not in _fc:
        f = ImageFont.truetype(F + name, int(sz))
        if axes: f.set_variation_by_axes(list(axes))
        _fc[k] = f
    return _fc[k]
def B(sz, wght=700, wdth=100, opsz=None):  # Bricolage axes order: opsz 12-96, wght 200-800, wdth 75-100
    return _vf("BricolageGrotesque[opsz,wdth,wght].ttf", sz, [opsz or max(12, min(96, sz)), wght, wdth])
def Q(sz, italic=True): return _vf("InstrumentSerif-Italic.ttf" if italic else "InstrumentSerif-Regular.ttf", sz)

def fill(im, w=W, h=H):
    im = im.convert("RGB"); r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + .5), int(im.height * r + .5)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def grade(im, sat=0.9, con=1.06, cool=0.0):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    a = np.clip((a - 0.5) * con + 0.5, 0, 1); s = a.mean(2, keepdims=True); a = s + (a - s) * sat
    if cool: a = a * np.array([1 - cool, 1 - cool * .3, 1 + cool * .6])
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

def vignette(im, k=0.55):
    yy, xx = np.mgrid[0:im.height, 0:im.width].astype(np.float32)
    d = np.sqrt(((xx - im.width / 2) / (im.width / 2)) ** 2 + ((yy - im.height / 2) / (im.height / 2)) ** 2)
    m = np.clip(1 - k * np.clip(d - 0.35, 0, None) ** 1.4, 0, 1)[..., None]
    return Image.fromarray((np.asarray(im).astype(np.float32) * m).astype(np.uint8))

def shadowed(layer, radius=16, alpha=170, dy=5):
    a = layer.getchannel("A").filter(ImageFilter.GaussianBlur(radius)).point(lambda v: int(v * alpha / 255))
    sh = Image.new("RGBA", layer.size, INK + (0,)); sh.putalpha(a)
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(layer)
    return out

def phone_bg(src, dim=0.42):
    """16:9 background from a vertical frame: blurred, dimmed, cooled copy"""
    bg = fill(src).filter(ImageFilter.GaussianBlur(38))
    return Image.fromarray((np.asarray(grade(bg, 0.6, 1.0, 0.08)).astype(np.float32) * dim).astype(np.uint8))

def phone(src, h=980, radius=46, tilt=0.0):
    """the vertical clip as a real screen: rounded corners, thin bezel light, optional slight perspective tilt"""
    w = int(h * src.width / src.height); im = grade(src.convert("RGB").resize((w, h), Image.LANCZOS), 0.95, 1.04)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=255)
    out = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); bz = Image.new("L", (w + 8, h + 8), 0)
    ImageDraw.Draw(bz).rounded_rectangle((0, 0, w + 7, h + 7), radius + 4, fill=255)
    out.paste((40, 44, 52, 255), (0, 0), bz); im = im.convert("RGBA"); im.putalpha(m); out.alpha_composite(im, (4, 4))
    if tilt:
        ww, hh = out.size; d = int(abs(tilt) * hh)
        quad = (0, 0, 0, hh, ww, hh - d, ww, d) if tilt > 0 else (0, d, 0, hh - d, ww, hh, ww, 0)
        out = out.transform(out.size, Image.QUAD, quad, Image.BICUBIC)
    return out

def stamp(d, xy, top, bottom, col=SCREEN):
    """phone-style timestamp: small date line over a bigger sentence-case label"""
    x, y = xy; d.text((x, y), top, font=B(30, 500), fill=col + (230,))
    d.text((x, y + 40), bottom, font=B(58, 700, 88), fill=WHITE + (255,))

def frame_race(src, time="9.89", wind="+1.5", line="“The fastest white man ever.”"):
    bg = vignette(grade(fill(src), 0.85, 1.08), 0.6); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    f = B(330, 800, 75); d.text((110, 120), time, font=f, fill=TRACK + (255,))
    tw = d.textlength(time, font=f); d.text((120 + tw, 190), wind, font=B(54, 600, 80), fill=WHITE + (235,))
    d.text((118, 470), "Music City Track Carnival · May 30, 2026", font=B(34, 500), fill=WHITE + (225,))
    d.text((112, 860), line, font=Q(86), fill=WHITE + (255,))
    out = bg.convert("RGBA"); out.alpha_composite(shadowed(L)); return out.convert("RGB")

def frame_phone(src, top="Snapchat · filmed around 2018", bottom="Posted by @TheErinBrown, Sept 14",
                redact=None, caption=None):
    out = phone_bg(src).convert("RGBA"); p = phone(src, 960)
    if redact:  # redact = list of boxes in source-frame coords -> pixelated blur
        sx = (p.width - 8) / src.width; sy = (p.height - 8) / src.height; core = p.crop((4, 4, p.width - 4, p.height - 4))
        for (a, b, c, e) in redact:
            box = (int(a * sx), int(b * sy), int(c * sx), int(e * sy)); reg = core.crop(box)
            reg = reg.resize((max(1, reg.width // 18), max(1, reg.height // 18)), Image.BILINEAR).resize(reg.size, Image.NEAREST)
            core.paste(reg, box)
        p.paste(core, (4, 4), core)
    px = 1400 - p.width // 2; out.alpha_composite(shadowed(p, 30, 200, 14), (px, 60))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); stamp(d, (110, 690), top, bottom)
    if caption: d.text((110, 860), caption, font=Q(64), fill=WHITE + (255,))
    out.alpha_composite(shadowed(L)); return out.convert("RGB")

def frame_quote(src, who, date, lines, lit):
    """statement/quote: footage dimmed under it; serif lines, one lit, the rest muted"""
    bg = fill(src).filter(ImageFilter.GaussianBlur(10)); bg = Image.fromarray((np.asarray(grade(bg, 0.5, 1.0, 0.1)).astype(np.float32) * 0.34).astype(np.uint8))
    out = vignette(bg, 0.7).convert("RGBA"); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((150, 150), who, font=B(44, 700, 90), fill=WHITE + (255,)); d.text((150, 206), date, font=B(30, 500), fill=SCREEN + (220,))
    y = 330
    for i, ln in enumerate(lines):
        d.text((150, y), ln, font=Q(70), fill=(WHITE + (255,)) if i in lit else (MUTE + (150,))); y += 92
    d.line((150, 300, 330, 300), fill=TRACK + (255,), width=4)
    out.alpha_composite(shadowed(L, 10, 120)); return out.convert("RGB")

if __name__ == "__main__":
    S = "/home/user/YouTube-/projects/sam-blaskowski/stills/"
    a = frame_race(Image.open(S + "race.png"))
    snap = Image.open(S + "snap.png")
    b = frame_phone(snap, top="Snapchat \u00b7 high school", bottom="Posted Sept 14, 2026", redact=[(0, 1520, 1080, 1660), (0, 770, 1080, 850)], caption="The N-word. Over and over.")
    c = frame_quote(Image.open(S + "dennis.png"), "Star Athletics", "Statement · Sept 23, 2026",
                    ["“Star Athletics does not condone racism,", "discrimination or bullying of any kind…",
                     "the appropriate next steps is to have", "Sam Blaskowski leave Star Athletics.”"], {2, 3})
    sheet = Image.new("RGB", (W, H * 3), INK)
    for i, f in enumerate((a, b, c)): sheet.paste(f, (0, H * i))
    sheet.resize((W // 2, H * 3 // 2), Image.LANCZOS).save("/home/user/YouTube-/projects/sam-blaskowski/style_frames.jpg", quality=90)
    for i, f in enumerate((a, b, c)): f.save(f"/tmp/claude-0/s/851109951036/scratchpad/sb_sf{i}.jpg", quality=92)
