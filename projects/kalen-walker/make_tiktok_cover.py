"""TikTok cover for the Kalen Walker video (1080x1920), built from the YouTube thumbnail's photo and title."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from rembg import remove, new_session
K = sys.argv[1]; OUT = sys.argv[2]; W, H = 1080, 1920
F = "/home/user/YouTube-/tools/fonts/BebasNeue-Regular.ttf"; CREAM = (246, 236, 214); RED = (232, 40, 32)
bg = Image.open(f"{K}/40fan_stribe_20.jpg").convert("RGB")
bg = bg.resize((int(bg.width * H / bg.height), H), Image.LANCZOS); l = (bg.width - W) // 2; bg = bg.crop((l, 0, l + W, H))
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(16))).enhance(0.5)
cut = remove(Image.open(f"{K}/prencaa_61.jpg").convert("RGB"), session=new_session("birefnet-portrait")); cut = cut.crop(cut.getbbox())
s = 1.55 * W / cut.width if cut.width > cut.height else 1.15 * H * 0.62 / cut.height
s = 0.62 * H / cut.height; cut = cut.resize((int(cut.width * s), int(cut.height * s)), Image.LANCZOS)
rgb = ImageEnhance.Contrast(cut.convert("RGB")).enhance(1.12).filter(ImageFilter.UnsharpMask(1.6, 60, 2)); rgb.putalpha(cut.split()[-1]); cut = rgb
im = bg.convert("RGBA"); x = (W - cut.width) // 2 - 40; y = H - cut.height + 40
lay = Image.new("RGBA", (W, H)); lay.alpha_composite(cut, (x, y)); im.alpha_composite(lay)
g = np.zeros((H, W, 4), np.uint8); g[..., 3] = (np.clip(1 - np.linspace(0, 1, H) / 0.45, 0, 1) * 190).astype(np.uint8)[:, None]
im.alpha_composite(Image.fromarray(g))
def txt(cx, y, t, size, fill):
    f = ImageFont.truetype(F, size); w = f.getlength(t)
    sh = Image.new("RGBA", (W, H)); ImageDraw.Draw(sh).text((cx - w / 2, y), t, font=f, fill=(0, 0, 0, 210))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (5, 9)); ImageDraw.Draw(im).text((cx - w / 2, y), t, font=f, fill=fill)
txt(W / 2, 150, "ONE NIGHT", 220, CREAM)
txt(W / 2, 360, "FRAUD?", 330, CREAM)
d = ImageDraw.Draw(im); d.rectangle([240, 700, 840, 707], fill=RED)
f = ImageFont.truetype(F, 110); d.text((250, 720), "9.94", font=f, fill=RED)
d.polygon([(470, 765), (530, 765), (530, 745), (568, 782), (530, 819), (530, 799), (470, 799)], fill=CREAM); d.text((600, 720), "10.2", font=f, fill=CREAM)
Image.fromarray(np.asarray(im.convert("RGB"))).save(OUT, quality=93); print("ok")
