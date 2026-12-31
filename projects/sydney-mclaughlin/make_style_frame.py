"""Sydney McLaughlin style frame: 'her own footage as evidence' identity.
Palette: ink #0B0B0E, paper #EDE6DC, rec-rose #E2475C, cold steel #8A93A3.
Type: Playfair Display (black italic / bold italic) + IBM Plex Mono."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np, sys
S = "/tmp/claude-0/s/851109951036/scratchpad/syd/sf"
F = "/home/user/YouTube-/tools/fonts/"
INK, PAPER, ROSE, STEEL = (11, 11, 14), (237, 230, 220), (226, 71, 92), (138, 147, 163)
W, H = 1920, 1080
def font(n, s): return ImageFont.truetype(F + n, s)
PLAY_BI, PLAY_B = "PlayfairDisplay-BoldItalic.ttf", "PlayfairDisplay-Black.ttf"
MONO, MONO_M = "IBMPlexMono-Regular.ttf", "IBMPlexMono-Medium.ttf"

def grade(im, sat=0.75, con=1.08, bright=1.0):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    a = np.asarray(im).astype(np.float32); a[..., 2] *= 1.04; a[..., 0] *= 0.98  # cool
    return Image.fromarray(np.clip(a * bright, 0, 255).astype(np.uint8))

def vignette(im, k=0.55):
    y, x = np.ogrid[:H, :W]; d = ((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2
    m = np.clip(1 - k * d, 0.25, 1)[..., None]
    return Image.fromarray((np.asarray(im).astype(np.float32) * m).astype(np.uint8))

def cover(im, w, h):
    r = max(w / im.width, h / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2; return im.crop((l, t, l + w, t + h))

def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); return m

def wrap(d, text, f, maxw):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) > maxw and line: out.append(line); line = w
        else: line = t
    return out + [line]

def frame_evidence():
    src = Image.open(f"{S}/car.png").convert("RGB")
    bg = grade(cover(src, W, H).filter(ImageFilter.GaussianBlur(38)), sat=0.5, bright=0.42)
    bg = vignette(bg, 0.7); d = ImageDraw.Draw(bg)
    pw, ph = 430, 956; px, py = 250, 62
    ph_im = grade(src.resize((pw, ph), Image.LANCZOS), sat=0.85, con=1.05)
    sh = Image.new("RGBA", (pw + 80, ph + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 40, pw + 40, ph + 40), 34, fill=(0, 0, 0, 170))
    bg.paste(sh.filter(ImageFilter.GaussianBlur(24)), (px - 40, py - 30), sh.filter(ImageFilter.GaussianBlur(24)))
    bg.paste(ph_im, (px, py), rounded(ph_im, 30))
    d.rounded_rectangle((px - 1, py - 1, px + pw, py + ph), 30, outline=(255, 255, 255, 60), width=2)
    # rec chip on the phone
    d.ellipse((px + 26, py + 30, px + 42, py + 46), fill=ROSE)
    d.text((px + 54, py + 25), "REC  02:30", font=font(MONO_M, 22), fill=PAPER)
    # metadata under/next to phone
    d.text((px, py + ph + 4 - 40), "", font=font(MONO, 18))
    x0 = 860
    d.text((x0, 250), "HER OWN VIDEO  ·  3 DAYS AFTER THE WORLD RECORD", font=font(MONO_M, 22), fill=STEEL)
    d.line((x0, 292, x0 + 120, 292), fill=ROSE, width=3)
    f = font(PLAY_BI, 66); y = 330
    q1 = "“The people I thought would be the most excited for me"
    for ln in wrap(d, q1, f, 900): d.text((x0, y), ln, font=f, fill=PAPER); y += 84
    for ln in wrap(d, "literally almost didn’t even care.”", f, 900): d.text((x0, y), ln, font=f, fill=ROSE); y += 84
    d.text((x0, y + 26), "SYDNEY McLAUGHLIN  ·  JUNE 2021", font=font(MONO, 22), fill=STEEL)
    return bg

def frame_chapter():
    src = Image.open(f"{S}/wrest.png").convert("RGB")
    bg = vignette(grade(cover(src, W, H), sat=0.55, con=1.1, bright=0.5), 0.8); d = ImageDraw.Draw(bg)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i in range(H): od.line((0, i, W, i), fill=(11, 11, 14, int(200 * max(0, (i - 420) / 660))))
    bg = Image.alpha_composite(bg.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(bg)
    x0 = 140
    d.text((x0, 640), "FILE 02 / 06", font=font(MONO_M, 24), fill=ROSE)
    d.text((x0 - 6, 676), "The Vlog Years", font=font(PLAY_B, 150), fill=PAPER)
    d.text((x0, 880), "YOUTUBE  ·  WEEKLY UPLOADS  ·  AGE 19", font=font(MONO, 24), fill=STEEL)
    # upload timeline with playhead
    ty = 960; d.line((x0, ty, W - 140, ty), fill=(255, 255, 255), width=1)
    yrs = list(range(2018, 2027)); span = (W - 280) / (len(yrs) - 1)
    for i, yv in enumerate(yrs):
        tx = x0 + i * span; d.line((tx, ty - 8, tx, ty + 8), fill=PAPER, width=2)
        d.text((tx - 26, ty + 16), str(yv), font=font(MONO, 18), fill=STEEL)
    ph = x0 + 1.4 * span; d.line((ph, ty - 26, ph, ty + 8), fill=ROSE, width=3); d.ellipse((ph - 7, ty - 34, ph + 7, ty - 20), fill=ROSE)
    return bg

a, b = frame_evidence(), frame_chapter()
a.save(sys.argv[1] if len(sys.argv) > 1 else "/home/user/YouTube-/projects/sydney-mclaughlin/style_frame_A.jpg", quality=92)
b.save("/home/user/YouTube-/projects/sydney-mclaughlin/style_frame_B.jpg", quality=92)
