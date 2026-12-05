"""Kalen Walker YouTube thumbnail (5 Dec 2026): clean style (one sharp real photo + big cream condensed question),
the format with the channel's best CTRs. Face: pre-NCAA 2025 interview frame; background: Kinnick crowd, fan video."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from rembg import remove, new_session
K = sys.argv[1]; OUT = sys.argv[2]; W, H = 1920, 1080
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"
bg = Image.open(f"{K}/40fan_stribe_20.jpg").convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
bg = ImageEnhance.Brightness(bg).enhance(0.55); bg = ImageEnhance.Color(bg).enhance(0.8)
src = Image.open(f"{K}/prencaa_61.jpg").convert("RGB")
cut = remove(src, session=new_session("birefnet-portrait"))
bb = cut.getbbox(); cut = cut.crop(bb)
s = 1.25 * H / cut.height; cut = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)
rgb = ImageEnhance.Contrast(cut.convert("RGB")).enhance(1.12).filter(ImageFilter.UnsharpMask(1.6, 60, 2)); rgb.putalpha(cut.split()[-1]); cut = rgb
x = W - cut.width + int(cut.width * 0.08); y = int(H * 0.02)
glow = Image.new("RGBA", (W, H)); glow.alpha_composite(cut, (x, y)); a = glow.split()[-1].filter(ImageFilter.GaussianBlur(30))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * 0.6)))
im = bg.convert("RGBA"); im.alpha_composite(sh, (-18, 10)); im.alpha_composite(glow)
# left gradient for text
g = np.zeros((H, W, 4), np.uint8); g[..., 3] = (np.clip(1 - np.linspace(0, 1, W) / 0.62, 0, 1) ** 1.3 * 170).astype(np.uint8)[None, :]
im.alpha_composite(Image.fromarray(g))
d = ImageDraw.Draw(im); CREAM = (246, 236, 214); RED = (232, 40, 32)
def txt(xy, t, size, fill):
    f = ImageFont.truetype(F, size)
    lay = Image.new("RGBA", (W, H)); ImageDraw.Draw(lay).text(xy, t, font=f, fill=(0, 0, 0, 200))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)), (6, 10)); ImageDraw.Draw(im).text(xy, t, font=f, fill=fill)
    return f.getbbox(t)
txt((90, 170), "ONE NIGHT", 250, CREAM)
txt((90, 420), "FRAUD?", 390, CREAM)
# photo-finish hairline + 9.94 tag
d = ImageDraw.Draw(im); d.rectangle([90, 860, 760, 868], fill=RED)
f = ImageFont.truetype(F, 120); d.text((90, 880), "9.94", font=f, fill=RED)
f2 = ImageFont.truetype(F, 120); d.polygon([(300, 925), (370, 925), (370, 905), (410, 945), (370, 985), (370, 965), (300, 965)], fill=CREAM); d.text((440, 880), "10.2", font=f2, fill=CREAM)
v = np.ones((H, W)); yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
v = np.clip(1 - 0.28 * np.clip(r - 0.6, 0, 1), 0, 1)
out = (np.asarray(im.convert("RGB")).astype(float) * v[..., None]).astype(np.uint8)
Image.fromarray(out).save(OUT, quality=93); print("ok", OUT)
