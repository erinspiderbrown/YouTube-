"""TikTok cover (1080x1920) from the user's YouTube thumbnail (megaphone + Australian relay): photo cropped on Erin, the
megaphone and the first two athletes, the photo's own stadium extended above and the grass below, title in the top third."""
from PIL import Image, ImageFilter, ImageDraw, ImageFont
import numpy as np
F = "/home/user/YouTube-/tools/fonts/Anton-Regular.ttf"
T = Image.open("thumbnail_youtube.jpg").convert("RGB"); W, H = T.size
cx1, cx2 = 0, 820
body = T.crop((cx1, 0, cx2, H)); body = body.resize((1080, round(H * 1080 / (cx2 - cx1))), Image.LANCZOS)
body = body.filter(ImageFilter.UnsharpMask(2, 50, 2))
y0 = 600
top = T.crop((cx1, 0, cx2, 160)).resize((1080, y0 + 200), Image.LANCZOS).filter(ImageFilter.GaussianBlur(22))
C = Image.new("RGB", (1080, 1920)); C.paste(top, (0, 0))
bot = T.crop((470, 600, 660, H)).resize((1080, 1920 - y0 - body.height + 200), Image.LANCZOS).filter(ImageFilter.GaussianBlur(20))
C.paste(bot, (0, y0 + body.height - 200))
m = Image.new("L", body.size, 255); d = ImageDraw.Draw(m)
for i in range(200): d.line([(0, i), (body.width, i)], fill=int(255 * (i / 200) ** 1.2))
for i in range(200): d.line([(0, body.height - 1 - i), (body.width, body.height - 1 - i)], fill=int(255 * i / 200))
C.paste(body, (0, y0), m)
g = Image.new("L", C.size, 0); dg = ImageDraw.Draw(g)
for y in range(760): dg.line([(0, y), (1080, y)], fill=int(150 * (1 - y / 760)))
for y in range(1350, 1920): dg.line([(0, y), (1080, y)], fill=int(170 * ((y - 1350) / 570) ** 1.2))
C = Image.composite(Image.new("RGB", C.size, (0, 0, 0)), C, g)
S = 3; L = Image.new("RGBA", (1080 * S, 640 * S), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
rows = [("I HECKLED", 150, (255, 255, 255)), ("AUSTRALIA'S", 178, (255, 205, 0)), ("FASTEST MEN", 150, (255, 255, 255))]
y = 20 * S
for t, sz, col in rows:
    f = ImageFont.truetype(F, sz * S); w = dl.textlength(t, font=f)
    dl.text(((1080 * S - w) / 2, y), t, font=f, fill=col + (255,), stroke_width=4 * S, stroke_fill=(0, 0, 0, 255)); y += int(sz * 1.18) * S
L = L.transform(L.size, Image.AFFINE, (1, 0.10, -0.10 * 320 * S, 0, 1, 0), Image.BICUBIC).resize((1080, 640), Image.LANCZOS)
sh = Image.new("RGBA", L.size, (0, 0, 0, 0)); sh.putalpha(L.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.8)))
C = C.convert("RGBA"); C.alpha_composite(sh, (6, 150)); C.alpha_composite(L, (0, 140)); C = C.convert("RGB")
g = Image.new("L", (1080, 1920), 0); dg = ImageDraw.Draw(g)
for r in range(0, 380, 4): dg.rectangle([r // 2, r, 1080 - r // 2, 1920 - r], outline=int(70 * (1 - r / 380)), width=4)
C = Image.composite(Image.new("RGB", C.size, (0, 0, 0)), C, g.filter(ImageFilter.GaussianBlur(30)))
n = np.random.default_rng(1).normal(0, 2.5, (1920, 1080, 1)).astype(int)
Image.fromarray(np.clip(np.asarray(C).astype(int) + n, 0, 255).astype("uint8")).save("tiktok_cover.jpg", quality=93)
print(body.size)
