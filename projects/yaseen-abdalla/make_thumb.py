"""YouTube thumbnail for the Yaseen video: US flag (his treadmill vlog) | Sudan flag (his Paris vlog), big cream question."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = "/tmp/claude-0/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3/scratchpad/yaseen/thumb"
FD = "/home/user/YouTube-/tools/fonts"
W, H = 1280, 720
L = Image.open(f"{S}/us_441.jpg").convert("RGB")      # 1280x720: face profile left, US flag right
R = Image.open(f"{S}/flag_835.jpg").convert("RGB")    # 1280x720: him carrying the Sudan flag
def grade(im, c=1.18, s=1.15, b=1.02):
    im = ImageEnhance.Contrast(im).enhance(c); im = ImageEnhance.Color(im).enhance(s); return ImageEnhance.Brightness(im).enhance(b)
lc = grade(L.crop((240, 0, 1280, 720)))
rc = grade(R.crop((300, 0, 1280, 720)))
out = Image.new("RGB", (W, H))
out.paste(lc.crop((60, 0, 760, 720)), (0, 0))
m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(560, 0), (W, 0), (W, H), (480, H)], fill=255)
canvas = Image.new("RGB", (W, H)); canvas.paste(rc, (W - rc.width, 0)); out.paste(canvas, (0, 0), m)
d = ImageDraw.Draw(out); d.line([(560, 0), (480, H)], fill=(245, 236, 214), width=8)
# darken bottom for the words
g = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(g)
for y in range(H): gd.line([(0, y), (W, y)], fill=int(max(0, (y - 380) / 340) ** 1.4 * 235))
out = Image.composite(Image.new("RGB", (W, H), (6, 8, 14)), out, g)
vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse([-300, -250, W + 300, H + 250], fill=255)
out = Image.composite(out, Image.new("RGB", (W, H), (0, 0, 0)), vig.filter(ImageFilter.GaussianBlur(120)).point(lambda v: 120 + v * 135 // 255))
txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(txt)
f1 = ImageFont.truetype(f"{FD}/BebasNeue-Regular.ttf", 200)
cream = (247, 236, 206)
td.text((52, 700), "NOT HIS RECORD?", font=f1, fill=cream + (255,), anchor="ls")
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((58, 708), "NOT HIS RECORD?", font=f1, fill=(0, 0, 0, 200), anchor="ls")
out = out.convert("RGBA"); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9))); out.alpha_composite(txt)
f2 = ImageFont.truetype(f"{FD}/BebasNeue-Regular.ttf", 92)
st = Image.new("RGBA", (380, 140), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
sd.rounded_rectangle([6, 6, 374, 134], 16, outline=(226, 40, 40, 255), width=8); sd.text((190, 104), "59:12", font=f2, fill=(226, 40, 40, 255), anchor="ms")
st = st.rotate(8, resample=Image.BICUBIC, expand=True)
out.alpha_composite(st, (24, 30))
out.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else f"{S}/thumb_v1.jpg", quality=94)
