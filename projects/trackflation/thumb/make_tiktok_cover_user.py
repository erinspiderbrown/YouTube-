"""TikTok cover 1080x1920 from the user's own YouTube thumbnail (HUGE PROBLEM, Asinga at Millrose): one photo, top extended with its own blurred background, title restyled big in the top third."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
D = "/home/user/YouTube-/projects/trackflation/thumb"
W, H = 1080, 1920
src = Image.open(f"{D}/user_thumb_huge_problem.png").convert("RGB")
# clean source plate: cover the old title (top-left) is outside this crop; crop on Asinga
ph = src.crop((960, 20, 1620, 941)).resize((1080, 1507), Image.LANCZOS)
ph = ImageEnhance.Contrast(ph).enhance(1.06).filter(ImageFilter.UnsharpMask(2, 80, 2))
top = ph.crop((0, 0, 1080, 480)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(22))
can = Image.new("RGB", (W, H)); can.paste(top, (0, 0)); can.paste(ph, (0, 470))
# soften the seam
seam = can.crop((0, 440, 1080, 505)).filter(ImageFilter.GaussianBlur(10)); can.paste(seam, (0, 440))
a = np.asarray(can).astype(float); yy, xx = np.mgrid[0:H, 0:W]
a *= np.clip(0.45 + (yy - 120) / 700, 0.45, 1.0)[..., None]
r = np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 1100) / 1150) ** 2); a *= np.clip(1.18 - 0.6 * r, 0.55, 1.0)[..., None]
a += np.random.normal(0, 3, a.shape)
can = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(can)
F = "/home/user/YouTube-/tools/fonts/Montserrat-BlackItalic.ttf"
def cline(txt, y, size, col):
    f = ImageFont.truetype(F, size); b = d.textbbox((0, 0), txt, font=f); x = (W - (b[2] - b[0])) // 2 - b[0]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 6, y + 8), txt, font=f, fill=(0, 0, 0, 210))
    c2 = Image.alpha_composite(can.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(7))).convert("RGB"); can.paste(c2)
    ImageDraw.Draw(can).text((x, y), txt, font=f, fill=col)
cline("HUGE", 70, 200, (250, 250, 250)); cline("PROBLEM", 270, 170, (236, 18, 28))
can.save(f"{D}/tiktok_cover_user.jpg", quality=95); can.resize((360, 640)).save("/tmp/claude-0/s/851109951036/scratchpad/tcu_s.jpg"); print("ok")
