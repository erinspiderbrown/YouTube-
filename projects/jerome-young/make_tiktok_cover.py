"""TikTok cover (1080x1920) built from the YouTube thumbnail's own parts: Jerome Young's real face
(Goodwill Games 1998 frame, Real-ESRGAN, birefnet cutout) on the textured blue, "THEY / HID / HIS TEST." stacked in the top third."""
import sys, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools")
from PIL import Image, ImageDraw, ImageFilter
import thumb_downfall as T
W, H = 1080, 1920; T.W, T.H = W, H
face_p, out = sys.argv[1], sys.argv[2]
im = T.textured_bg((22, 48, 110))
face = Image.open(face_p); face = face.crop(face.getbbox()); face = T.grade_face(face)
s = 1180 / face.height; face = face.resize((int(face.width * s), int(face.height * s)), Image.LANCZOS)
if False:
    s2 = W * 1.05 / face.width; face = face.resize((int(face.width * s2), int(face.height * s2)), Image.LANCZOS)
x, y = (W - face.width) // 2 + 20, H - face.height - 120
al = np.asarray(face.split()[-1].filter(ImageFilter.GaussianBlur(2))).astype(np.float32)
yy = np.arange(face.height)[:, None] + y
fh = face.height; ly = np.arange(fh)[:, None]; xx = np.arange(face.width)[None, :]
side = np.clip(np.minimum(xx, face.width - 1 - xx) / (face.width * 0.14), 0, 1)
lower = np.clip((ly - fh * 0.62) / (fh * 0.3), 0, 1)
al *= np.minimum(1 - lower * (1 - side), np.clip((fh - ly) / (fh * 0.16), 0, 1))
a = Image.fromarray(al.astype(np.uint8)); face.putalpha(a)
glow = Image.new("RGBA", face.size, (0, 0, 0, 0)); glow.putalpha(a.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.6)))
im.alpha_composite(glow, (x, y + 10)); im.alpha_composite(face, (x, y))
left = T.text_img("THEY", T.ITAL, 120, (255, 255, 255))
big = T.text_img("HID", T.BLOCK, 380, (235, 16, 22), 4, (120, 0, 0))
right = T.text_img("HIS TEST.", T.ITAL, 120, (255, 255, 255))
T.paste_shadow(im, left, ((W - left.width) // 2, 150))
T.paste_shadow(im, big, ((W - big.width) // 2, 250), 18, 0.8, (8, 12))
ry = 250 + big.height - 40; rx = (W - right.width) // 2
T.paste_shadow(im, right, (rx, ry))
ul = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ul)
x0, x1, yb = rx + 30, rx + right.width - 25, ry + right.height - 14
d.polygon([(x0, yb - 7), (x1, yb - 10), (x1 + 4, yb + 6), (x0 - 2, yb + 9)], fill=(250, 222, 30, 255))
im.alpha_composite(ul.filter(ImageFilter.GaussianBlur(1)))
im.convert("RGB").save(out, quality=94); print("ok", face.size, x, y)
