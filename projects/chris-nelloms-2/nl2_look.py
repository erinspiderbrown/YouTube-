"""Chris Nelloms 2 ("The Questions") visual identity: THE RECORD.
A late-night, cinematic true-crime look built from this story: 2 a.m. in Dayton, the court record, the questions nobody answered.
- Grade: cold, crisp, deep blue-black shadows, bone highlights. No grain, no vintage.
- Palette: ink #0A0C10, night steel #1B2430, bone paper #EDE7DB, cold grey #93A1AC, one accent: dried oxblood #8E2A24
  (used only as thin drawn lines: underlines, rules, the question index). No pills, boxes, glass panels or yellow numbers.
- Type: Bodoni Moda (high-contrast editorial serif) for questions/quotes, Hanken Grotesk for small labels (sentence case,
  normal tracking), Fragment Mono for docket numbers and dates.
- Archive footage floats as a lit 4:3 print in dark space (slight perspective, soft shadow), 2.39:1 letterbox on cards.
- Court documents are typeset pages shot at an angle with depth-of-field; the key line gets an oxblood underline drawn on.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance

FD = "/home/user/YouTube-/tools/fonts"
W, H = 1920, 1080
INK = (10, 12, 16); STEEL = (27, 36, 48); BONE = (237, 231, 219); GREY = (147, 161, 172); OX = (142, 42, 36)
LB = 138  # 2.39:1 letterbox bar height at 1080p


def bodoni(sz, wght=500, opsz=None, italic=False):
    f = ImageFont.truetype(f"{FD}/BodoniModa-Italic[opsz,wght].ttf" if italic else f"{FD}/BodoniModa[opsz,wght].ttf", sz)
    try:
        f.set_variation_by_axes([min(96, max(6, opsz or sz // 2)), wght])
    except Exception:
        pass
    return f


def hanken(sz, wght=500):
    f = ImageFont.truetype(f"{FD}/HankenGrotesk[wght].ttf", sz)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f


def mono(sz):
    return ImageFont.truetype(f"{FD}/FragmentMono-Regular.ttf", sz)


# ------------------------------------------------------------------ grade
def grade(im, cool=1.0, crush=0.06, sat=0.78):
    """Crisp cold grade: lift contrast, crush blacks to blue-ink, desaturate, warm-neutral highlights."""
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    l = a @ np.array([.299, .587, .114], np.float32)
    a = l[..., None] + (a - l[..., None]) * sat
    a = np.clip((a - crush) / (1 - crush), 0, 1)
    a = a * a * (3 - 2 * a) * 0.55 + a * 0.45                      # soft S-curve
    sh = (1 - l)[..., None] ** 2
    a = a + sh * np.array([-0.018, 0.0, 0.035], np.float32) * cool  # blue shadows
    hi = l[..., None] ** 3
    a = a + hi * np.array([0.02, 0.012, -0.01], np.float32)         # bone highlights
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def vignette(im, k=0.55):
    y, x = np.mgrid[0:im.height, 0:im.width].astype(np.float32)
    d = ((x / im.width - .5) ** 2 * 1.2 + (y / im.height - .5) ** 2 * 1.6)
    m = np.clip(1 - d * k * 2.2, 0, 1) ** 1.4
    a = np.asarray(im).astype(np.float32) * m[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def letterbox(im, h=LB):
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, h], fill=(0, 0, 0)); d.rectangle([0, H - h, W, H], fill=(0, 0, 0)); return im


# ------------------------------------------------------------------ backgrounds
def night_bg(src=None, blur=38, dark=0.32):
    """Dark field: a heavily blurred, darkened copy of the shot (or plain ink-steel gradient)."""
    if src is None:
        y = np.linspace(0, 1, H)[:, None, None]
        a = np.array(STEEL, np.float32) * (1 - y) * 0.7 + np.array(INK, np.float32) * (0.3 + y * 0.7)
        return Image.fromarray(np.repeat(a, W, 1).astype(np.uint8))
    b = src.convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    b = ImageEnhance.Brightness(grade(b, sat=0.4)).enhance(dark)
    return b


def _persp_coeffs(src_pts, dst_pts):
    A = []; B = []
    for (x, y), (u, v) in zip(dst_pts, src_pts):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, np.float64), np.array(B, np.float64)).tolist()


def place(canvas, card, quad, shadow=True, sh_off=(26, 34), sh_blur=40, sh_alpha=150):
    """Warp `card` (RGBA) onto quad [(tl),(tr),(br),(bl)] on canvas, with a soft drop shadow."""
    cw, ch = card.size
    co = _persp_coeffs([(0, 0), (cw, 0), (cw, ch), (0, ch)], quad)
    warped = card.convert("RGBA").transform(canvas.size, Image.PERSPECTIVE, co, Image.BICUBIC)
    if shadow:
        a = warped.split()[3].point(lambda v: min(sh_alpha, v))
        sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); sh.putalpha(a)
        sh = ImageChops.offset(sh, *sh_off).filter(ImageFilter.GaussianBlur(sh_blur))
        canvas.alpha_composite(sh)
    canvas.alpha_composite(warped)
    return canvas


def archive_print(frame43, w=1180, border=0):
    """A 4:3 archive frame, graded, with a thin bone keyline: reads as a lit print, not a TV inset."""
    h = int(w * 3 / 4)
    im = grade(frame43.convert("RGB").resize((w, h), Image.LANCZOS), sat=0.85, crush=0.04)
    card = Image.new("RGBA", (w + 2 * border, h + 2 * border), BONE + (255,))
    card.paste(im, (border, border))
    d = ImageDraw.Draw(card); d.rectangle([0, 0, card.width - 1, card.height - 1], outline=(237, 231, 219, 90), width=2)
    return card


def floating_archive(frame43, drift=0.0, tilt=0.035):
    """Dark night field + the archive print floating slightly turned (drift 0..1 animates the turn)."""
    bg = night_bg(frame43).convert("RGBA")
    card = archive_print(frame43)
    cw, ch = card.size; cx, cy = W / 2 + 40 * (drift - .5), H / 2 + 6
    t = tilt * (1 - 2 * drift) * 0.6 + tilt * 0.4
    s = 0.98 + 0.03 * drift
    hw, hh = cw * s / 2, ch * s / 2
    quad = [(cx - hw, cy - hh * (1 - t)), (cx + hw, cy - hh * (1 + t)), (cx + hw, cy + hh * (1 + t)), (cx - hw, cy + hh * (1 - t))]
    place(bg, card, quad)
    return vignette(bg.convert("RGB"), 0.5)


# ------------------------------------------------------------------ text pieces
def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]


def wrap(d, s, f, maxw):
    out, cur = [], ""
    for w_ in s.split():
        t = (cur + " " + w_).strip()
        if text_w(d, t, f) <= maxw: cur = t
        else: out.append(cur); cur = w_
    if cur: out.append(cur)
    return out


def question_card(bg, n, q, sub=None, reveal=1.0):
    """Chapter card: 'Question 03' index with a drawn oxblood rule, the question in big Bodoni italic. Letterboxed."""
    im = bg.convert("RGB").copy(); d = ImageDraw.Draw(im, "RGBA")
    x0 = 220; y0 = 400
    d.text((x0, y0 - 86), f"Question {n:02d}", font=hanken(30, 500), fill=GREY)
    rl = int(380 * min(1, reveal * 1.6))
    d.line([(x0, y0 - 34), (x0 + rl, y0 - 34)], fill=OX, width=3)
    f = bodoni(118, 480, 96, italic=True)
    lines = wrap(d, q, f, W - 2 * x0 - 80)
    a = int(255 * min(1, max(0, reveal * 1.4 - 0.2)))
    for i, ln in enumerate(lines):
        d.text((x0 - 4, y0 + i * 132), ln, font=f, fill=BONE + (a,))
    if sub:
        d.text((x0, y0 + len(lines) * 132 + 30), sub, font=hanken(32, 400), fill=GREY + (a,))
    return letterbox(im)


def lower_third(im, name, role, src, t=1.0):
    d = ImageDraw.Draw(im, "RGBA"); x, y = 150, H - 250
    a = int(255 * min(1, t))
    d.line([(x, y), (x + int(56 * t), y)], fill=OX + (a,), width=3)
    d.text((x, y + 18), name, font=bodoni(58, 520, 60), fill=BONE + (a,))
    d.text((x, y + 92), role, font=hanken(28, 450), fill=(205, 210, 214, a))
    d.text((x, y + 132), src, font=mono(21), fill=GREY + (int(a * .85),))
    return im


def source_tag(im, s):
    d = ImageDraw.Draw(im, "RGBA"); f = mono(19)
    d.text((W - 60 - text_w(d, s, f), H - 58), s, font=f, fill=(200, 205, 210, 170)); return im


def quote_card(bg, quote, who, when, reveal=1.0):
    im = bg.convert("RGB").copy(); d = ImageDraw.Draw(im, "RGBA")
    f = bodoni(76, 440, 72, italic=True); x0 = 260; maxw = W - 2 * x0
    lines = wrap(d, "\u201c" + quote + "\u201d", f, maxw)
    lh = 96; y0 = H // 2 - (len(lines) * lh) // 2 - 40
    a = int(255 * min(1, reveal * 1.3))
    for i, ln in enumerate(lines):
        d.text((x0 - (22 if i == 0 else 0), y0 + i * lh), ln, font=f, fill=BONE + (a,))
    yb = y0 + len(lines) * lh + 40
    d.line([(x0, yb), (x0 + 48, yb)], fill=OX + (a,), width=3)
    d.text((x0 + 70, yb - 18), who, font=hanken(30, 550), fill=(222, 224, 226, a))
    d.text((x0 + 70, yb + 22), when, font=mono(22), fill=GREY + (a,))
    return letterbox(im)


# ------------------------------------------------------------------ court document
def court_page(head, lines, hl=None, pw=1300, ph=1700, cite=None):
    """A typeset court-opinion page (paper, ruled caption, serif body). hl = index of the line to underline later."""
    pg = Image.new("RGBA", (pw, ph), (238, 234, 225, 255)); d = ImageDraw.Draw(pg)
    nz = (np.random.default_rng(7).normal(0, 2.2, (ph, pw, 1))).astype(np.int16)  # paper tooth (static, subtle)
    a = np.asarray(pg).astype(np.int16); a[..., :3] = np.clip(a[..., :3] + nz, 0, 255); pg = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(pg)
    fb = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf", 40)
    fh = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", 40)
    y = 120
    for h_ in head:
        tw = text_w(d, h_, fh); d.text(((pw - tw) // 2, y), h_, font=fh, fill=(30, 28, 26)); y += 56
    y += 30; d.line([(120, y), (pw - 120, y)], fill=(40, 38, 36), width=2); y += 60
    pos = []
    for ln in lines:
        d.text((150, y), ln, font=fb, fill=(34, 32, 30)); pos.append((150, y, 150 + text_w(d, ln, fb), y + 44)); y += 62
    if cite:
        d.text((150, ph - 140), cite, font=fb, fill=(90, 88, 84))
    return pg, pos


def doc_shot(page, pos, hl, prog=1.0, push=0.0):
    """Page shot at an angle in a dark room: perspective, depth of field away from the key line, drawn underline."""
    pg = page.copy(); d = ImageDraw.Draw(pg)
    if hl is not None and prog > 0:
        x0, y0, x1, y1 = pos[hl]
        d.line([(x0 - 6, y1 + 6), (x0 + (x1 - x0 + 12) * min(1, prog), y1 + 6)], fill=OX + (255,), width=6)
    bg = night_bg(None).convert("RGBA")
    pw, ph = pg.size
    s = 1.08 + 0.10 * push
    cx, cy = W * 0.52, H * 0.5 + (ph / 2 - (pos[hl][1] if hl is not None else ph / 2)) * 0.62 * s
    hw = pw * 0.62 * s / 2; hh = ph * 0.62 * s / 2
    k = 0.10
    quad = [(cx - hw * (1 - k), cy - hh), (cx + hw * (1 + k * .3), cy - hh * 1.04), (cx + hw * (1 + k), cy + hh * 1.06), (cx - hw * (1 - k * .2), cy + hh)]
    place(bg, pg, quad, sh_off=(30, 40), sh_blur=50, sh_alpha=170)
    out = bg.convert("RGB")
    # depth of field: sharp band at H/2, blur grows away from it
    bl = out.filter(ImageFilter.GaussianBlur(7))
    y = np.abs(np.linspace(0, 1, H) - 0.5)[:, None]
    m = Image.fromarray((np.clip((y - 0.08) * 4.2, 0, 1) * 255).astype(np.uint8)).resize((W, H))
    out = Image.composite(bl, out, m)
    # cold key light from top-left
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    lm = np.clip(1.15 - ((xx / W - .25) ** 2 + (yy / H - .15) ** 2) * 1.3, 0.55, 1.1)
    a = np.asarray(out).astype(np.float32) * lm[..., None] * np.array([0.97, 0.99, 1.03], np.float32)
    return vignette(Image.fromarray(a.clip(0, 255).astype(np.uint8)), 0.45)
