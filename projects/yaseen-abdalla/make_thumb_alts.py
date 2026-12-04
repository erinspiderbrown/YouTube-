"""Alternate thumbnail ideas for the Yaseen video (B, C, D). A = make_thumb.py (US flag | Sudan flag)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = "/tmp/claude-0/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3/scratchpad/yaseen/thumb"
FD = "/home/user/YouTube-/tools/fonts"; W, H = 1280, 720
CREAM, RED, WHITE = (247, 236, 206), (226, 40, 40), (255, 255, 255)
B = lambda s: ImageFont.truetype(f"{FD}/BebasNeue-Regular.ttf", s)
def grade(im, c=1.2, s=1.15): return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)
def fill(im, cx, cy, scale):
    im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    x0 = max(0, min(im.width - W, int(cx * scale - W / 2))); y0 = max(0, min(im.height - H, int(cy * scale - H / 2)))
    return im.crop((x0, y0, x0 + W, y0 + H))
def shadowtext(img, xy, txt, f, col, anchor="ls", blur=8):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 5, xy[1] + 7), txt, font=f, fill=(0, 0, 0, 210), anchor=anchor)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(img).text(xy, txt, font=f, fill=col + (255,), anchor=anchor)
def leftdark(img, x1=760):
    g = Image.new("L", (W, H), 0); d = ImageDraw.Draw(g)
    for x in range(W): d.line([(x, 0), (x, H)], fill=int(max(0, 1 - x / x1) ** 1.2 * 225))
    return Image.composite(Image.new("RGB", (W, H), (8, 10, 16)), img, g)
def stamp(txt, sub, col=RED, size=96, rot=7):
    f = B(size); w = int(f.getlength(txt)) + 70; h = size + (70 if sub else 40)
    s = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle([4, 4, w - 4, h - 4], 14, outline=col + (255,), width=7); d.text((w / 2, size + 12), txt, font=f, fill=col + (255,), anchor="ms")
    if sub: d.text((w / 2, h - 18), sub, font=B(34), fill=col + (255,), anchor="ms")
    return s.rotate(rot, resample=Image.BICUBIC, expand=True)

# B: Sudan singlet close-up + his bio claim struck through
im = grade(Image.open(f"{S}/p_602.jpg").convert("RGB")); im = fill(im, 640 + 120, 300, 1.15)
im = im.transpose(Image.FLIP_LEFT_RIGHT)   # face to the right (the singlet flag patch reads fine mirrored? no: keep orientation)
im = grade(Image.open(f"{S}/p_602.jpg").convert("RGB")); im = fill(im, 520, 330, 1.2)
canvas = Image.new("RGB", (W, H)); canvas.paste(im, (250, 0)); canvas.paste(im.crop((0, 0, 250, H)).filter(ImageFilter.GaussianBlur(30)), (0, 0))
o = leftdark(canvas, 820).convert("RGBA"); d = ImageDraw.Draw(o)
f = ImageFont.truetype(f"{FD}/LibreFranklin-SemiBold.ttf", 44)
line = "Half Marathon American Record"; d.text((54, 190), "HIS BIO:", font=B(54), fill=(200, 196, 186, 255), anchor="ls")
d.text((54, 252), line, font=f, fill=WHITE + (255,), anchor="ls"); d.text((54, 308), "(59:12)", font=f, fill=WHITE + (255,), anchor="ls")
d.line([(48, 236), (60 + f.getlength(line), 228)], fill=RED + (255,), width=9)
shadowtext(o, (48, 640), "NOT HIS.", B(250), CREAM)
o.convert("RGB").save(f"{S}/thumb_B.jpg", quality=94)

# C: the treadmill grimace + flag, "AMERICAN RECORD?" with a SUDAN stamp
im = grade(Image.open(f"{S}/t_601.jpg").convert("RGB"), 1.15, 1.1); im = fill(im, 660, 330, 1.25)
o = leftdark(im, 600).convert("RGBA")
shadowtext(o, (40, 300), "AMERICAN", B(190), WHITE); shadowtext(o, (40, 470), "RECORD?", B(190), CREAM)
st = stamp("RUNS FOR SUDAN", "", (0, 170, 100), 70, -6); o.alpha_composite(st, (40, 520))
o.convert("RGB").save(f"{S}/thumb_C.jpg", quality=94)

# D: big face in Sudan kit, 3 words downfall-style: "PICK A FLAG."
im = grade(Image.open(f"{S}/p_866.jpg").convert("RGB")); im = fill(im, 820, 380, 1.35)
o = leftdark(im, 700).convert("RGBA")
shadowtext(o, (48, 250), "PICK A", B(170), WHITE); shadowtext(o, (40, 520), "FLAG.", B(330), RED)
d = ImageDraw.Draw(o); d.rectangle([52, 548, 470, 562], fill=(255, 205, 40, 255))
o.convert("RGB").save(f"{S}/thumb_D.jpg", quality=94)

sh = Image.new("RGB", (2 * 640 + 10, 2 * 360 + 10), (20, 20, 20))
for i, n in enumerate(["thumb_v4", "thumb_B", "thumb_C", "thumb_D"]):
    t = Image.open(f"{S}/{n}.jpg").resize((640, 360)); ImageDraw.Draw(t).text((14, 10), "ABCD"[i], font=B(48), fill=(255, 230, 0))
    sh.paste(t, ((i % 2) * 650, (i // 2) * 370))
sh.save(f"{S}/thumb_options.jpg", quality=90)
