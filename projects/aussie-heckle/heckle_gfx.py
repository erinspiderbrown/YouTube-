"""Graphics for the Aussie heckle cartoon. Identity = "receipts": torn thermal-receipt cards with a red
rubber stamp (the heckler pulling receipts), comic speech bubbles for real quotes, comic-burst chapter cards,
Bangers captions for the cartoon dialogue. All PNGs are 1920x1080 RGBA overlays."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/home/user/YouTube-/tools/fonts/"
BANG = F + "Bangers-Regular.ttf"; LUCK = F + "LuckiestGuy-Regular.ttf"; MONO = F + "CourierPrime-Bold.ttf"
W, H = 1920, 1080
PAPER = (246, 241, 228, 255); INK = (28, 26, 30, 255); RED = (214, 38, 30, 255)
YEL = (255, 214, 10, 255); GRN = (0, 132, 61, 255)


def font(p, s): return ImageFont.truetype(p, s)


def stroke_text(d, xy, txt, f, fill=(255, 255, 255, 255), sw=8, sfill=(0, 0, 0, 255), anchor="mm"):
    d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=sfill, anchor=anchor)


def stamp(text, color=RED, size=78, angle=-12):
    f = font(BANG, size); tw = int(f.getlength(text)) + 60; th = size + 40
    im = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, tw - 4, th - 4], 10, outline=color, width=7)
    d.rounded_rectangle([14, 14, tw - 14, th - 14], 6, outline=color, width=3)
    d.text((tw / 2, th / 2 + 4), text, font=f, fill=color, anchor="mm")
    # worn ink: knock out random specks
    rnd = random.Random(len(text)); px = im.load()
    for _ in range(tw * th // 30):
        x, y = rnd.randrange(tw), rnd.randrange(th)
        if px[x, y][3]: px[x, y] = (color[0], color[1], color[2], rnd.choice([0, 60, 120]))
    return im.rotate(angle, expand=True, resample=Image.BICUBIC)


def receipt(title, lines, total=None, stamp_txt=None, stamp_col=RED, width=640, pos=(1240, 520), angle=-3):
    """lines: list of (left, right) or str ('-' = dashed rule)."""
    fm = font(MONO, 34); fb = font(MONO, 48); ft = font(BANG, 30)
    rows = []
    for l in lines: rows.append(("rule", None) if l == "-" else ("row", l))
    h = 150 + sum(26 if k == "rule" else 52 for k, _ in rows) + (110 if total else 30) + (195 if stamp_txt else 0)
    card = Image.new("RGBA", (width, h), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    # torn zigzag edges
    poly = [(0, 14)] + [(x, 14 + (8 if (x // 16) % 2 else 0)) for x in range(0, width + 1, 16)] + [(width, 14)]
    poly += [(width, h - 14)] + [(x, h - 14 - (8 if (x // 16) % 2 else 0)) for x in range(width, -1, -16)] + [(0, h - 14)]
    d.polygon(poly, fill=PAPER)
    d.text((width / 2, 62), "THE HECKLER'S RECEIPTS", font=ft, fill=(90, 86, 90, 255), anchor="mm")
    d.text((width / 2, 112), title, font=fb, fill=INK, anchor="mm")
    y = 150
    for k, l in rows:
        if k == "rule":
            for x in range(36, width - 36, 18): d.line([(x, y + 10), (x + 9, y + 10)], fill=INK, width=3)
            y += 26; continue
        if isinstance(l, tuple):
            d.text((40, y + 8), l[0], font=fm, fill=INK); d.text((width - 40, y + 8), l[1], font=fm, fill=INK, anchor="ra")
        else:
            d.text((40, y + 8), l, font=fm, fill=INK)
        y += 52
    if total:
        for x in range(36, width - 36, 18): d.line([(x, y + 10), (x + 9, y + 10)], fill=INK, width=3)
        d.text((40, y + 32), total[0], font=fb, fill=INK); d.text((width - 40, y + 32), total[1], font=fb, fill=INK, anchor="ra")
    if stamp_txt:
        s = stamp(stamp_txt, stamp_col)
        card.alpha_composite(s, (int((width - s.width) / 2), h - s.height + 6))
    card = card.rotate(angle, expand=True, resample=Image.BICUBIC)
    return place(card, pos)


def place(card, pos, shadow=True):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x, y = int(pos[0] - card.width / 2), int(pos[1] - card.height / 2)
    if shadow:
        sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); sh.putalpha(card.getchannel("A").point(lambda a: a * 0.55))
        sh = sh.filter(ImageFilter.GaussianBlur(14)); out.alpha_composite(sh, (x + 14, y + 20))
    out.alpha_composite(card, (x, y)); return out


def wrap(txt, f, maxw):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines


def bubble(quote, who, pos=(1180, 330), width=1100, tail="left"):
    f = font(BANG, 66); fs = font(BANG, 40)
    lines = wrap(f"“{quote}”", f, width - 120)
    h = 90 + len(lines) * 76 + 70
    im = Image.new("RGBA", (width + 40, h + 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, width + 10, h], 60, fill=(255, 255, 255, 255), outline=INK, width=9)
    tx = 160 if tail == "left" else width - 160
    d.polygon([(tx - 40, h - 6), (tx + 40, h - 6), (tx - 70 if tail == "left" else tx + 70, h + 100)], fill=(255, 255, 255, 255))
    d.line([(tx - 40, h - 4), (tx - 70 if tail == "left" else tx + 70, h + 100), (tx + 40, h - 4)], fill=INK, width=9, joint="curve")
    y = 60
    for l in lines: d.text((width / 2 + 10, y), l, font=f, fill=INK, anchor="ma"); y += 76
    d.text((width - 40, y + 10), "— " + who, font=fs, fill=RED, anchor="ra")
    return place(im.rotate(1.5, expand=True, resample=Image.BICUBIC), pos)


def burst(cx, cy, r1, r2, n=18, fill=YEL, seed=3):
    rnd = random.Random(seed); pts = []
    for i in range(n * 2):
        a = math.pi * i / n; r = (r2 if i % 2 == 0 else r1) * rnd.uniform(0.92, 1.08)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def chapter(num, name, sub):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon(burst(960, 520, 330, 560, 20), fill=(0, 0, 0, 255))
    d.polygon(burst(960, 520, 300, 520, 20), fill=YEL)
    stroke_text(d, (960, 360), f"HECKLE #{num}", font(BANG, 120), fill=RED, sw=10)
    stroke_text(d, (960, 520), name, font(LUCK, 150), fill=(255, 255, 255, 255), sw=14)
    stroke_text(d, (960, 670), sub, font(BANG, 70), fill=(255, 255, 255, 255), sw=8)
    return im


def title(top, big, sub):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    stroke_text(d, (960, 640), top, font(BANG, 90), fill=YEL, sw=9)
    stroke_text(d, (960, 800), big, font(LUCK, 170), sw=16)
    stroke_text(d, (960, 950), sub, font(BANG, 80), sw=9)
    return im


def caption(txt, y=930, size=76):
    """Cartoon-dialogue caption. Words wrapped in [] are drawn yellow (numbers/keywords)."""
    f = font(BANG, size); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    toks = txt.split(); plain = " ".join(t.strip("[]") for t in toks)
    lines = wrap(plain, f, 1500)
    hi = {t.strip("[]").strip(",.!?").upper() for t in toks if t.startswith("[")}
    yy = y - (len(lines) - 1) * (size + 6)
    for l in lines:
        x = 960 - f.getlength(l) / 2
        for w in l.split(" "):
            c = YEL if w.strip(",.!?").upper() in hi else (255, 255, 255, 255)
            d.text((x, yy), w, font=f, fill=c, stroke_width=7, stroke_fill=(0, 0, 0, 255), anchor="ls")
            x += f.getlength(w + " ")
        yy += size + 6
    return im


def tag(text, pos=(60, 60), col=RED):
    """Small corner tag (INSTANT REPLAY etc)."""
    f = font(BANG, 64); tw = int(f.getlength(text)) + 60
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([pos[0], pos[1], pos[0] + tw, pos[1] + 96], 14, fill=col, outline=INK, width=6)
    d.text((pos[0] + tw / 2, pos[1] + 50), text, font=f, fill=(255, 255, 255, 255), anchor="mm")
    return im
