"""TikTok cover 1080x1920 from the user's own thumbnail photo (thumb/thumb_user.png): Henner mid-frame, the photo's own wall
blurred above and below, the thumbnail's text (white "This Is" / giant red "Bad") in the top third."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P = "/home/user/YouTube-/projects/patrick-henner"; F = "/home/user/YouTube-/tools/fonts"
W, H = 1080, 1920
src = Image.open(f"{P}/thumb/thumb_user.png").convert("RGB")
x0, x1 = 20, 760
sub = src.crop((x0, 0, x1, src.height)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
top = 600
bg = src.crop((x0, 0, x1, src.height)).resize((round(sub.width * H / sub.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(45))
bx = (bg.width - W) // 2; bg = bg.crop((bx, 0, bx + W, H)); bg = ImageEnhance.Brightness(bg).enhance(0.55)
cv = bg.copy(); hh = sub.height; ys = np.arange(hh)[:, None]
a = np.clip(ys / 240, 0, 1) * np.clip((hh - 1 - ys) / 140, 0, 1) * np.ones((1, W))
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.3 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.55) / (H / 2)) ** 2 * 0.5)
cv = Image.fromarray(np.clip(c * np.clip(vig, 0.5, 1)[..., None], 0, 255).astype(np.uint8))
f1, f2 = ImageFont.truetype(f"{F}/Anton-Regular.ttf", 150), ImageFont.truetype(f"{F}/Anton-Regular.ttf", 330)
def txt(s, f, y, fill, sh=0.18):
    w = f.getlength(s); x = (W - w) / 2
    L = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((x, 60), s, font=f, fill=fill, stroke_width=4, stroke_fill=(0, 0, 0))
    L = L.transform(L.size, Image.AFFINE, (1, sh, -sh * 350, 0, 1, 0), Image.BICUBIC)   # italic slant
    sd = L.split()[3].filter(ImageFilter.GaussianBlur(14)); shadow = Image.new("RGBA", L.size, (0, 0, 0, 255)); shadow.putalpha(sd.point(lambda v: int(v * 0.85)))
    cv.paste(shadow, (8, y + 12), shadow); cv.paste(L, (0, y), L)
txt("This Is", f1, 70, (255, 255, 255))
txt("Bad", f2, 200, (232, 24, 24))
d = ImageDraw.Draw(cv); d.line([(240, 700), (560, 688), (860, 680)], fill=(220, 20, 20), width=16, joint="curve")
cv.save(f"{P}/tiktok_cover.jpg", quality=94); print("ok")
