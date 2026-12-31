"""Vertical TikTok cover for the Jordan Hasay video, from the user's own "WHERE DID SHE GO?" thumbnail photo.
Tight vertical crop on Hasay (clear of the old title) -> extend the top with the photo's own dark stadium
-> sharpen, grade, vignette, light grain -> the thumbnail's title, big, in the top third.
"""
import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

P = "/home/user/YouTube-/projects/jordan-hasay"
OUT = sys.argv[1] if len(sys.argv) > 1 else f"{P}/tiktok_cover.jpg"
im = cv2.imread(f"{P}/thumbnail_user.png")             # 1672 x 941
X0, X1 = 664, 1520                                      # crop right of the old "?"
m = np.zeros(im.shape[:2], np.uint8)                    # paint out the old title's edge ("DID", "?")
r = (slice(120, 540), slice(600, 840)); m[r] = (im[r].min(axis=2) > 150) * 255
m = cv2.dilate(m, np.ones((11, 11), np.uint8))
im = cv2.inpaint(im, m, 11, cv2.INPAINT_TELEA)
c = im[:, X0:X1]                                        # 856 x 941
H = int(round((X1 - X0) * 16 / 9))                      # 1522
E = H - c.shape[0]                                      # rows to add on top
# fill the top with the photo's own background: mirrored top band, heavily blurred, darkened
fl = cv2.resize(c[:28], (c.shape[1], E + 120), interpolation=cv2.INTER_CUBIC)   # stretch the crowd band above her head
fl = cv2.GaussianBlur(fl, (0, 0), 30)
canvas = np.zeros((H, c.shape[1], 3), np.uint8)
canvas[E:] = c; canvas[:E] = fl[120:]
k = 200; a = (np.linspace(0, 1, k) ** 1.5)[:, None, None]       # seamless blend into the real photo
blurc = cv2.GaussianBlur(c[:k + 60], (0, 0), 26)[:k]
canvas[E:E + k] = (blurc * (1 - a) + c[:k] * a).astype(np.uint8)
from rembg import remove, new_session                   # keep her hair sharp through the blend
sm = np.array(remove(Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)), only_mask=True, session=new_session("u2net")))
sm = cv2.GaussianBlur(sm, (0, 0), 2.5).astype(np.float32)[:k, :, None] / 255
b = 110                                                 # smooth the join line itself (background only)
cb = cv2.GaussianBlur(canvas, (0, 0), 28)[E - b:E + b].astype(np.float32)
w = (1 - np.abs(np.linspace(-1, 1, 2 * b)))[:, None, None] ** 0.7
fullm = np.zeros((2 * b, c.shape[1], 1), np.float32); fullm[b:] = sm[:b]
w = w * (1 - fullm)
canvas[E - b:E + b] = (canvas[E - b:E + b] * (1 - w) + cb * w).astype(np.uint8)
canvas[E:E + k] = (canvas[E:E + k] * (1 - sm) + c[:k] * sm).astype(np.uint8)
img = cv2.resize(canvas, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
img = cv2.addWeighted(img, 1.45, cv2.GaussianBlur(img, (0, 0), 2.0), -0.45, 0)
f = img.astype(np.float32) / 255
f = np.clip((f - 0.5) * 1.1 + 0.5, 0, 1)
yy, xx = np.mgrid[0:1920, 0:1080]
v = 1 - 0.5 * (((xx - 560) / 780) ** 2 + ((yy - 1150) / 1250) ** 2)
f *= np.clip(v, 0.5, 1)[..., None]
f += np.random.default_rng(7).normal(0, 0.011, f.shape)
base = Image.fromarray(cv2.cvtColor((np.clip(f, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")

# title: the thumbnail's own look (white heavy condensed caps, soft dark shadow), top third
font = ImageFont.truetype("/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf", 250)
lines = ["WHERE DID", "SHE GO?"]
t = Image.new("RGBA", base.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(t)
glow = Image.new("RGBA", base.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
y = 150; pos = []
for ln in lines:
    bb = dt.textbbox((0, 0), ln, font=font, stroke_width=5); w = bb[2] - bb[0]
    pos.append(((1080 - w) // 2 - bb[0], y - bb[1])); y += (bb[3] - bb[1]) + 18
for (x, y0), ln in zip(pos, lines):
    dg.text((x + 4, y0 + 10), ln, font=font, fill=(0, 0, 0, 220), stroke_width=16, stroke_fill=(0, 0, 0, 220))
    dt.text((x, y0), ln, font=font, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(255, 255, 255, 255))
glow = glow.filter(ImageFilter.GaussianBlur(18))
out = Image.alpha_composite(Image.alpha_composite(base, glow), t)
out.convert("RGB").save(OUT, quality=95)
print("wrote", OUT, "text bottom y", y)
