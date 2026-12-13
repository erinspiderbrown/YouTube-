"""TikTok cover (1080x1920) from the user's own thumbnail ("CHEATING EXPOSED", runner between two officers):
the photo's text and arrow are inpainted away, the group fills the width, the top is the same photo blurred,
and the thumbnail's own title (white CHEATING / red EXPOSED, heavy condensed italic) sits in the top third."""
import sys, numpy as np, cv2
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
W, H = 1080, 1920
src = cv2.imread(sys.argv[1]); out = sys.argv[2]
hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
# everything above the people's heads becomes a soft out-of-focus fill (the text sat on plain blurred asphalt);
# the officers' hats and Rosie's head are kept, with only the letter fill inpainted where it crossed them.
people = np.zeros(src.shape[:2], np.uint8)
cv2.ellipse(people, (405, 200), (120, 72), 12, 0, 360, 255, -1)        # left officer hat
cv2.rectangle(people, (300, 235), (540, 420), 255, -1)                 # left officer head
cv2.ellipse(people, (668, 250), (92, 112), 0, 0, 360, 255, -1)          # Rosie's head
cv2.ellipse(people, (1080, 130), (114, 70), 6, 0, 360, 255, -1)       # right officer hat
cv2.rectangle(people, (975, 170), (1190, 420), 255, -1)                # right officer head
people[300:, :] = 255
people = people > 0
white = (hsv[..., 2] > 165) & (hsv[..., 1] < 60)
red = ((hsv[..., 0] < 8) | (hsv[..., 0] > 170)) & (hsv[..., 1] > 110) & (hsv[..., 2] > 90)
face = np.zeros(src.shape[:2], bool)
for x0_, y0_, x1_, y1_ in [(590, 175, 760, 340), (975, 180, 1180, 330), (330, 245, 540, 380)]:
    face[y0_:y1_, x0_:x1_] = True
mt = (people & ~face & (white | red)).astype(np.uint8) * 255
mt[:, :] = np.where(np.arange(src.shape[0])[:, None] < 260, mt, 0)
mt = cv2.dilate(mt, np.ones((9, 9), np.uint8)); mt[face] = 0
clean = cv2.inpaint(src, mt, 5, cv2.INPAINT_TELEA)
bgm = (~people).astype(np.uint8) * 255
tone = src[300:430, 1250:1650].reshape(-1, 3).mean(0)                    # the real asphalt tone just under the text (no people there)
fill = np.ones((300, src.shape[1], 3)) * tone
g = np.linspace(0.82, 1.0, 300)[:, None, None]
fill = np.vstack([np.clip(fill * g, 0, 255).astype(np.uint8), clean[300:]])
fill = cv2.GaussianBlur(fill, (0, 0), 8)
fa = cv2.GaussianBlur(bgm, (0, 0), 6)[..., None] / 255.0
clean = (clean * (1 - fa) + fill * fa).astype(np.uint8)
h2 = cv2.cvtColor(clean, cv2.COLOR_BGR2HSV)                                # second pass: leftover letter edges around the hats
w2_ = (h2[..., 2] > 150) & (h2[..., 1] < 70); r2_ = ((h2[..., 0] < 10) | (h2[..., 0] > 168)) & (h2[..., 1] > 90) & (h2[..., 2] > 80)
m2 = ((w2_ | r2_) & ~face).astype(np.uint8) * 255; m2[260:] = 0
m2 = cv2.dilate(m2, np.ones((9, 9), np.uint8)); m2[face] = 0
clean = cv2.inpaint(clean, m2, 7, cv2.INPAINT_TELEA)
cv2.imwrite(out.replace(".jpg", "_clean.jpg"), clean)
img = Image.fromarray(cv2.cvtColor(clean, cv2.COLOR_BGR2RGB))
x0, x1 = 210, 1300
sub = img.crop((x0, 0, x1, img.height)); s = W / sub.width
sub = sub.resize((W, round(sub.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
top = int(sys.argv[3]) if len(sys.argv) > 3 else 760
bg = img.resize((round(img.width * H / img.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.5); cx = round(((x0 + x1) / 2) * H / img.height)
bg = bg.crop((cx - W // 2, 0, cx + W // 2, H))
cv = bg.copy()
hh = sub.height; ys = np.arange(hh)[:, None]; xs = np.arange(W)[None, :]
a = np.clip(ys / 200, 0, 1) * np.clip((hh - 1 - ys) / 120, 0, 1) * np.ones((1, W))
a = np.minimum(a, np.clip(np.minimum(xs, W - 1 - xs) / 30, 0, 1))
cv.paste(sub, (0, top), Image.fromarray((a * 255).astype(np.uint8)))
c = np.asarray(cv).astype(np.float32); yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
vig = 1 - 0.3 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H * 0.6) / (H / 2)) ** 2 * 0.5)
c = np.clip((c - 128) * 1.06 + 128, 0, 255) * np.clip(vig, 0.45, 1)[..., None]
c += np.random.default_rng(3).normal(0, 2.5, c.shape)
cv = Image.fromarray(c.clip(0, 255).astype(np.uint8)).convert("RGBA")
F = "/home/user/YouTube-/tools/fonts/Anton-Regular.ttf"
def word(txt, size, col):
    f = ImageFont.truetype(F, size); l, t, r, b = f.getbbox(txt); pad = 60
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=col)
    k = 0.18; return im.transform(im.size, Image.AFFINE, (1, k, -k * im.height / 2, 0, 1, 0), Image.BICUBIC)
def put(im, xy):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[-1].filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.85)))
    cv.alpha_composite(sh, (xy[0] + 6, xy[1] + 12)); cv.alpha_composite(im, xy)
w1 = word("CHEATING", 250, (255, 255, 255, 255)); w2 = word("EXPOSED", 250, (236, 18, 24, 255))
k = min(1, (W - 40) / max(w1.width, w2.width)); w1 = w1.resize((int(w1.width * k), int(w1.height * k)), Image.LANCZOS); w2 = w2.resize((int(w2.width * k), int(w2.height * k)), Image.LANCZOS)
put(w1, ((W - w1.width) // 2, 200)); put(w2, ((W - w2.width) // 2, 200 + w1.height - 130))
cv.convert("RGB").save(out, quality=94); print("ok", sub.size, top, w1.size, w2.size)
