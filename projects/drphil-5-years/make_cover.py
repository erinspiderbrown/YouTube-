"""Vertical cover (1080x1920) for the Dr. Phil 5-years video: then (Dr. Phil) vs now."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
sys.path.insert(0, "/home/user/YouTube-/projects/drphil-5-years")
import dpgfx as G
S = "/tmp/claude-0/s/851109951036/scratchpad/drphil/thumb/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/YouTube-/projects/drphil-5-years/thumb/cover_vertical.jpg"
W, H = 1080, 1920
SEAM = 840
cv = Image.new("RGB", (W, H), (12, 11, 10))

def grade(im, c=1.12, s=0.92, b=0.98):
    im = ImageEnhance.Contrast(im).enhance(c)
    im = ImageEnhance.Color(im).enhance(s)
    return ImageEnhance.Brightness(im).enhance(b)

# THEN: Dr. Phil, shocked
phil = Image.open(S + "s_45.png").convert("RGB")
cx, top, cw = 1040, 0, 1060
ch = int(cw * (SEAM + 60) / W)
phil = phil.crop((cx - cw // 2, top, cx + cw // 2, top + ch)).resize((W, SEAM + 60), Image.LANCZOS)
phil = grade(ImageOps.grayscale(phil).convert("RGB"), c=1.18, b=0.92)   # B&W = the past
cv.paste(phil, (0, 0))

# NOW: Erin today, smiling (crop above the burned-in caption)
now = Image.open(S + "k_4.5.png").convert("RGB")
EXT = 100
k = W / 720
BR = 585
body = now.crop((0, 0, 720, BR)).resize((W, int(BR * k)), Image.LANCZOS)
_th = H - SEAM - EXT - int(BR * k) + 2
tail = ImageOps.flip(body.crop((0, body.height - _th, W, body.height))).filter(ImageFilter.GaussianBlur(6))
_b = Image.new("RGB", (W, H - SEAM - EXT)); _b.paste(body, (0, 0)); _b.paste(tail, (0, int(BR * k) - 2)); body = _b
body = body.filter(ImageFilter.UnsharpMask(2, 80, 2))
ext = now.crop((0, 0, 300, 40)).resize((W, EXT), Image.BICUBIC).filter(ImageFilter.GaussianBlur(18))
nowp = Image.new("RGB", (W, H - SEAM)); nowp.paste(ext, (0, 0)); nowp.paste(body, (0, EXT))
# blend the seam between extension and photo
m = Image.new("L", (W, H - SEAM), 0); md = ImageDraw.Draw(m)
for y in range(60): md.line([(0, EXT + y), (W, EXT + y)], fill=int(255 * y / 60))
md.rectangle((0, EXT + 60, W, H), fill=255)
nowp = Image.composite(nowp, Image.new("RGB", nowp.size), m)
nowp.paste(ext.crop((0, 0, W, EXT + 0)), (0, 0), Image.new("L", (W, EXT), 255))
nowp = Image.composite(nowp, ext.resize((W, H - SEAM)), m)
cv.paste(grade(nowp, c=1.1, s=1.05, b=1.0), (0, SEAM))

d = ImageDraw.Draw(cv, "RGBA")
# dark gradients for type
for y in range(0, 340):
    d.line([(0, SEAM - 260 + y), (W, SEAM - 260 + y)], fill=(10, 9, 8, int(235 * (y / 260) ** 1.6)))
for y in range(0, 380):
    d.line([(0, SEAM + y), (W, SEAM + y)], fill=(10, 9, 8, int(225 * (1 - y / 380) ** 1.2)))
for y in range(0, 340):
    d.line([(0, H - 340 + y), (W, H - 340 + y)], fill=(10, 9, 8, min(255, int(300 * (y / 340) ** 1.1))))
for y in range(0, 220):
    d.line([(0, y), (W, y)], fill=(10, 9, 8, int(170 * (1 - y / 220) ** 1.5)))
# seam rule (receipt tear line)
for x in range(60, W - 60, 22):
    d.line([(x, SEAM), (x + 11, SEAM)], fill=G.PAPER + (200,), width=3)

def mono(sz, w=600): return G.mono(sz, w) if hasattr(G, "mono") else None

L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
t = ImageDraw.Draw(L)
M = 64
# labels
G.tracked(t, (M, 80), "THEN  ·  2021", G.mono(30, 600), G.PAPER + (235,), track=0.22)
G.tracked(t, (M, SEAM + 22), "NOW  ·  2026", G.mono(30, 600), G.GREEN + (255,), track=0.22)
# seam headline
f1 = G.serif(150, it=True)
t.text((M - 6, SEAM - 30), "Not one dime.", font=f1, fill=G.PAPER, anchor="ls")
f0 = G.mono(34, 500)
G.tracked(t, (M, SEAM - 210), "DR. PHIL TOLD MY PARENTS:", f0, G.PAPER + (230,), track=0.14)
# under the seam: the receipt
f2 = G.serif(185)
t.text((M - 8, SEAM + 228), "$21,300", font=f2, fill=G.GREEN, anchor="ls")
G.tracked(t, (M, SEAM + 252), "IN ONE MONTH · TIKTOK + YOUTUBE", G.mono(28, 600), G.PAPER + (240,), track=0.12)
sh = G.shadow(L, r=16, op=0.75)
cv = cv.convert("RGBA")
cv.alpha_composite(sh); cv.alpha_composite(L)
# vignette
vg = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(vg)
vd.ellipse((-260, -200, W + 260, H + 200), fill=255); vg = vg.filter(ImageFilter.GaussianBlur(160))
dark = Image.new("RGBA", (W, H), (0, 0, 0, 150)); dark.putalpha(ImageOps.invert(vg).point(lambda v: int(v * 0.6)))
cv.alpha_composite(dark)
cv.convert("RGB").save(OUT, quality=95)
print(OUT)
