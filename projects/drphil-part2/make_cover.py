"""Vertical cover (1080x1920) for Dr. Phil Part 2: Austin got the hookup, I got a lecture."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
sys.path.insert(0, "/home/user/YouTube-/projects/drphil-5-years")
import dpgfx as G
C = "/tmp/claude-0/s/851109951036/scratchpad/dp2/cov/"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/YouTube-/projects/drphil-part2/tiktok_cover.jpg"
W, H = 1080, 1920
SEAM = 960
cv = Image.new("RGB", (W, H), (12, 11, 10))

def grade(im, c=1.12, s=0.95, b=1.0):
    im = ImageEnhance.Contrast(im).enhance(c)
    im = ImageEnhance.Color(im).enhance(s)
    return ImageEnhance.Brightness(im).enhance(b)

def fill(src, box, out_h, y_off=0):
    im = Image.open(C + src).convert("RGB").crop(box)
    k = W / im.width
    im = im.resize((W, int(im.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
    return im.crop((0, y_off, W, y_off + out_h))

# TOP: Austin, smiling in his hard hat (colour = the good life)
top = fill("a_265.png", (0, 250, 576, 762), SEAM)
cv.paste(grade(top, c=1.1, s=1.08), (0, 0))
# BOTTOM: me at 19 on the show, head down (B&W)
bot = fill("u_496.png", (0, 250, 576, 762), H - SEAM, y_off=0)
cv.paste(grade(ImageOps.grayscale(bot).convert("RGB"), c=1.2, b=0.95), (0, SEAM))

d = ImageDraw.Draw(cv, "RGBA")
for y in range(320):   # under the top headline
    d.line([(0, SEAM - 320 + y), (W, SEAM - 320 + y)], fill=(10, 9, 8, int(235 * (y / 320) ** 1.5)))
for y in range(260):
    d.line([(0, SEAM + y), (W, SEAM + y)], fill=(10, 9, 8, int(215 * (1 - y / 260) ** 1.3)))
for y in range(420):
    d.line([(0, H - 420 + y), (W, H - 420 + y)], fill=(10, 9, 8, min(255, int(290 * (y / 420) ** 1.2))))
for y in range(200):
    d.line([(0, y), (W, y)], fill=(10, 9, 8, int(170 * (1 - y / 200) ** 1.5)))
for x in range(60, W - 60, 22):
    d.line([(x, SEAM), (x + 11, SEAM)], fill=G.PAPER + (200,), width=3)

L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
t = ImageDraw.Draw(L)
M = 64
G.tracked(t, (M, 80), "PART 2  ·  ONE WEEK LATER", G.mono(30, 600), G.PAPER + (235,), track=0.22)
G.tracked(t, (M, SEAM - 205), "AUSTIN, 22, SIX FIGURES:", G.mono(32, 600), G.GREEN + (255,), track=0.14)
t.text((M - 6, SEAM - 40), "The hookup.", font=G.serif(150, it=True), fill=G.PAPER, anchor="ls")
G.tracked(t, (M, H - 330), "ME, 19, BROKE COLLEGE KID:", G.mono(32, 600), G.RED + (255,), track=0.14)
t.text((M - 6, H - 165), "A lecture.", font=G.serif(150, it=True), fill=G.PAPER, anchor="ls")
G.tracked(t, (M, H - 110), "SAME SHOW  ·  SAME DREAM", G.mono(28, 600), G.PAPER + (220,), track=0.18)
sh = G.shadow(L, r=16, op=0.75)
cv = cv.convert("RGBA")
cv.alpha_composite(sh); cv.alpha_composite(L)
vg = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(vg)
vd.ellipse((-260, -200, W + 260, H + 200), fill=255); vg = vg.filter(ImageFilter.GaussianBlur(160))
dark = Image.new("RGBA", (W, H), (0, 0, 0, 150)); dark.putalpha(ImageOps.invert(vg).point(lambda v: int(v * 0.6)))
cv.alpha_composite(dark)
cv.convert("RGB").save(OUT, quality=95)
print(OUT)
