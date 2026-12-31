"""East Germany thumbnails 1 and 4 for comparison (real frames only).
T1 downfall style: Andreas Krieger (real TWS interview frame) on textured blue, "THEY CALLED IT / VITAMINS".
T4: the real Oral-Turinabol packs (ABC 20/20 frame) next to a real GDR swim-team frame, "THEY WERE 14".
python3 make_thumbs.py THUMBDIR OUTDIR"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from thumb_downfall import textured_bg, grade_face, text_img, paste_shadow, BLOCK, ITAL, W, H

src, out = sys.argv[1], sys.argv[2]

def save(im, name):
    rgb = im.convert("RGB"); rgb.save(f"{out}/{name}_HD.jpg", quality=95, subsampling=0)
    rgb.resize((1280, 720), Image.LANCZOS).save(f"{out}/{name}.jpg", quality=95, subsampling=0, optimize=True)

def underline(im, x0, x1, yb):
    ul = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ul)
    d.polygon([(x0, yb - 7), (x1, yb - 11), (x1 + 4, yb + 7), (x0 - 2, yb + 10)], fill=(250, 222, 30, 255))
    im.alpha_composite(ul.filter(ImageFilter.GaussianBlur(1)))

# ---- T1
im = textured_bg((22, 48, 110))
face = Image.open(f"{src}/krieger_cut.png"); face = face.crop(face.getbbox()); face = grade_face(face)
s = H * 1.12 / face.height; face = face.resize((int(face.width * s), int(face.height * s)), Image.LANCZOS)
x, y = W - face.width + 90, H - face.height + 60
al = face.split()[-1]
yy = np.arange(face.height)[:, None]; xx = np.arange(face.width)[None, :]
side = np.clip(np.minimum(xx, face.width - 1 - xx) / (face.width * 0.12), 0, 1)
lower = np.clip((yy - face.height * 0.62) / (face.height * 0.2), 0, 1)
al = Image.fromarray((np.asarray(al).astype(np.float32) * (1 - lower * (1 - side))).astype(np.uint8)); face.putalpha(al)
glow = Image.new("RGBA", face.size, (0, 0, 0, 0)); glow.putalpha(al.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.6)))
im.alpha_composite(glow, (x, y + 10)); im.alpha_composite(face, (x, y))
small = text_img("THEY CALLED IT", ITAL, 120, (255, 255, 255))
big = text_img("VITAMINS", BLOCK, 290, (235, 16, 22), 3, (120, 0, 0))
paste_shadow(im, small, (40, 170)); paste_shadow(im, big, (20, 300), 18, 0.8, (8, 12))
underline(im, 70, 40 + small.width - 40, 170 + small.height - 16)
save(im, "thumb1_vitamins")

# ---- T4
def fill(p, box_w, box_h, crop=None):
    f = Image.open(p).convert("RGB")
    if crop: f = f.crop(crop)
    s = max(box_w / f.width, box_h / f.height); f = f.resize((int(f.width * s) + 1, int(f.height * s) + 1), Image.LANCZOS)
    l, t = (f.width - box_w) // 2, (f.height - box_h) // 2
    return f.crop((l, t, l + box_w, t + box_h))
im = Image.new("RGB", (W, H))
pills = fill(f"{src}/p/a_225.jpg", 1150, H, crop=(20, 40, 480, 318))
pills = ImageEnhance.Contrast(pills).enhance(1.15); pills = ImageEnhance.Brightness(pills).enhance(0.75)
pills = pills.filter(ImageFilter.UnsharpMask(2, 80, 2)); im.paste(pills, (0, 0))
girl = fill(f"{src}/girl_3188.jpg", 900, H, crop=(90, 0, 420, 360))
girl = ImageEnhance.Contrast(girl).enhance(1.1); girl = girl.filter(ImageFilter.UnsharpMask(2, 80, 2))
m = np.clip(np.arange(900)[None, :] / 200.0, 0, 1) * np.ones((H, 1))
im.paste(girl, (W - 900, 0), Image.fromarray((m * 255).astype(np.uint8)))
im = im.convert("RGBA")
y_, x_ = np.mgrid[0:H, 0:W].astype(np.float32)
vig = np.clip(1 - 0.6 * (((x_ - W / 2) / W) ** 2 * 2 + ((y_ - H / 2) / H) ** 2 * 2), 0, 1)
arr = np.asarray(im).astype(np.float32); arr[..., :3] *= vig[..., None]; im = Image.fromarray(arr.astype(np.uint8))
small = text_img("THEY WERE", ITAL, 150, (255, 255, 255))
big = text_img("14", BLOCK, 560, (235, 16, 22), 4, (120, 0, 0))
paste_shadow(im, small, (60, 160)); paste_shadow(im, big, (70, 330), 20, 0.85, (10, 14))
underline(im, 90, 60 + small.width - 40, 160 + small.height - 16)
save(im, "thumb4_14")
print("ok")
