"""Trackflation TikTok cover 1080x1920: syringe close-up from the thumbnail photo, graded dark, title in the top third (thumbnail's own style)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
D = "/home/user/YouTube-/projects/trackflation/thumb"; F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
W, H = 1080, 1920
src = Image.open(f"{D}/src_syringe.jpg").convert("RGB")
ph = src.crop((600, 0, 1300, 1080)).resize((1080, 1666), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.2).filter(ImageFilter.UnsharpMask(3, 120, 2))
can = Image.new("RGB", (W, H), (10, 10, 14))
# extend top: mirrored, blurred photo top so there is no seam
top = ph.crop((0, 0, 1080, 260)).transpose(Image.FLIP_TOP_BOTTOM).resize((1080, 254)).filter(ImageFilter.GaussianBlur(18))
can.paste(top, (0, 0)); can.paste(ph, (0, 254))
a = np.asarray(can).astype(float) * np.array([0.90, 0.94, 1.0]); yy, xx = np.mgrid[0:H, 0:W]
r = np.sqrt(((xx - 560) / 900) ** 2 + ((yy - 1050) / 1000) ** 2)
a *= np.clip(1.15 - 0.85 * r, 0.12, 1.0)[..., None]
a *= np.clip(0.25 + (yy - 250) / 700, 0.25, 1.0)[..., None]          # darken the top third for the title
a += np.random.normal(0, 3.5, a.shape)
can = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(can)
def cline(txt, y, size, col):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), txt, font=f); x = (W - (b[2] - b[0])) // 2 - b[0]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 6, y + 8), txt, font=f, fill=(0, 0, 0, 200))
    can.paste(Image.alpha_composite(can.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(6))).convert("RGB"))
    d.text((x, y), txt, font=f, fill=col); return d.textbbox((x, y), txt, font=f)
WH = (246, 246, 246); RED = (222, 22, 34)
cline("HIGH SCHOOL", 150, 112, WH); cline("KIDS ON", 290, 124, WH)
bb = cline("DRUGS", 430, 230, RED)
sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sw)
pts = [(bb[0] + 10 + t * (bb[2] - bb[0] - 20), bb[3] + 34 - 34 * (t - 0.15) * (1 - t) - 12 * t) for t in np.linspace(0, 1, 60)]
for i in range(59): sd.line([pts[i], pts[i + 1]], fill=RED + (255,), width=max(3, int(24 * (1 - abs(i / 59 - 0.45)))))
can = Image.alpha_composite(can.convert("RGBA"), sw.filter(ImageFilter.GaussianBlur(0.8))).convert("RGB")
can.save(f"{D}/tiktok_cover_tf.jpg", quality=95); can.resize((360, 640)).save("/tmp/claude-0/s/851109951036/scratchpad/tcov_s.jpg"); print("ok")
