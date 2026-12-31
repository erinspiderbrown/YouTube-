"""Usain Bolt / SSL style frames: 'the account statement' identity.
Motif: a bank statement / ledger. Security-paper guilloche lines, mono figures, the balance draining.
Palette: ledger green #0D241D, paper #EFE8D6, debit red #C2362B, aged gold #B8995A, steel #7F8C86.
Type: Fraunces SemiBold (heads) + Instrument Serif Italic (quotes) + Martian Mono (figures)."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np, math, sys
S = "/tmp/claude-0/s/851109951036/scratchpad/bolt/sf"
F = "/home/user/YouTube-/tools/fonts/"
GREEN, PAPER, RED, GOLD, STEEL, INK = (13, 36, 29), (239, 232, 214), (194, 54, 43), (184, 153, 90), (127, 140, 134), (20, 22, 20)
W, H = 1920, 1080
def font(n, s, wght=None):
    f = ImageFont.truetype(F + n, s)
    if wght:
        try: f.set_variation_by_axes([100, wght] if "Martian" in n else [wght])
        except Exception: pass
    return f
FR, IS, MM = "Fraunces-SemiBold.ttf", "InstrumentSerif-Italic.ttf", "MartianMono[wdth,wght].ttf"

def grade(im, sat=0.8, con=1.1, bright=1.0, warm=1.03):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    a = np.asarray(im).astype(np.float32); a[..., 0] *= warm; a[..., 2] *= 0.97
    return Image.fromarray(np.clip(a * bright, 0, 255).astype(np.uint8))

def guilloche(w, h, col, alpha=38, n=26):
    """security-paper rosette lines, like the background of a bank statement"""
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(n):
        pts = []
        for i in range(0, w + 8, 8):
            y = h * (k + .5) / n + 14 * math.sin(i / 37 + k * .7) + 9 * math.sin(i / 11.3 + k)
            pts.append((i, y))
        d.line(pts, fill=col + (alpha,), width=1)
    return L

def grain(im, amt=6):
    a = np.asarray(im).astype(np.int16); a += np.random.randint(-amt, amt + 1, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def frame_statement(out):
    bg = Image.new("RGB", (W, H), GREEN)
    # Bolt, right side, cropped above TVJ lower third, graded into the green world
    b = Image.open(f"{S}/bolt54.png").convert("RGB").crop((520, 0, 1720, 790))
    b = grade(b.resize((int(b.width * 1080 / 790), 1080), Image.LANCZOS), sat=.7, con=1.2, bright=.62)
    bx = W - b.width + 160
    m = Image.new("L", b.size, 255); md = np.asarray(m).astype(np.float32)
    ramp = np.clip((np.arange(b.width) - 40) / 520, 0, 1)[None, :] * np.clip(1.15 - ((np.arange(b.height)[:, None] - 520) / 700) ** 2 * 0, 0, 1); md = md * ramp
    bg.paste(b, (bx, 0), Image.fromarray(md.astype(np.uint8)))
    bg = Image.alpha_composite(bg.convert("RGBA"), guilloche(W, H, GOLD, 22)).convert("RGB")
    d = ImageDraw.Draw(bg)
    # statement card
    cx, cy, cw, ch = 130, 170, 860, 700
    sh = Image.new("RGBA", (cw + 120, ch + 120), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((60, 60, cw + 60, ch + 60), fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(30)); bg.paste(sh, (cx - 60, cy - 40), sh)
    card = Image.new("RGB", (cw, ch), PAPER)
    card = Image.alpha_composite(card.convert("RGBA"), guilloche(cw, ch, (40, 90, 70), 30, 40)).convert("RGB")
    c = ImageDraw.Draw(card)
    c.text((48, 40), "STOCKS & SECURITIES LTD", font=font(MM, 22, 600), fill=GREEN)
    c.text((48, 74), "CLIENT ACCOUNT STATEMENT  ·  WELLJEN LTD", font=font(MM, 18, 400), fill=STEEL)
    c.line((48, 118, cw - 48, 118), fill=GREEN, width=2)
    rows = [("MAR 2012", "INITIAL DEPOSIT", "6,200,000.00", INK, False),
            ("OCT 31, 2022", "STATEMENT BALANCE", "12,700,000.00", INK, False),
            ("JAN 11, 2023", "ACTUAL BALANCE", "12,000.00", RED, True)]
    y = 160
    for dt, lab, amt, col, last in rows:
        c.text((48, y), dt, font=font(MM, 18, 500), fill=STEEL)
        c.text((268, y), lab, font=font(MM, 17, 500), fill=INK)
        f = font(MM, 28 if last else 23, 700 if last else 500)
        tw = c.textlength("US$ " + amt, font=f); c.text((cw - 48 - tw, y - 4), "US$ " + amt, font=f, fill=col)
        y += 78; c.line((48, y - 22, cw - 48, y - 22), fill=(200, 192, 172), width=1)
    # the gap, big
    c.text((48, y + 10), "missing", font=font(IS, 54), fill=RED)
    c.text((48, y + 74), "US$12,688,000", font=font(FR, 92), fill=RED)
    c.line((48, ch - 70, cw - 48, ch - 70), fill=GREEN, width=1)
    c.text((48, ch - 54), "Figures as reported by the Jamaica Gleaner, 2023-2024", font=font(MM, 15, 400), fill=STEEL)
    card = card.rotate(-1.2, resample=Image.BICUBIC, expand=True, fillcolor=GREEN)
    bg.paste(card, (cx - 8, cy - 10))
    d = ImageDraw.Draw(bg)
    d.text((1440, 960), "USAIN BOLT", font=font(MM, 22, 600), fill=PAPER)
    d.text((1440, 994), "January 27, 2023", font=font(MM, 18, 400), fill=GOLD)
    grain(bg, 5).save(out, quality=93)

def frame_quote(out):
    src = Image.open(f"{S}/beijing.png").convert("RGB")
    bg = grade(src.filter(ImageFilter.GaussianBlur(6)), sat=.35, con=1.05, bright=.38)
    ov = Image.new("RGBA", (W, H), GREEN + (150,)); bg = Image.alpha_composite(bg.convert("RGBA"), ov)
    bg = Image.alpha_composite(bg, guilloche(W, H, GOLD, 26)).convert("RGB")
    d = ImageDraw.Draw(bg)
    d.text((220, 300), "HER SLOGAN, ACCORDING TO SOURCES", font=font(MM, 22, 500), fill=GOLD)
    d.line((220, 346, 340, 346), fill=RED, width=3)
    d.text((212, 380), "“My clients trust me.", font=font(IS, 128), fill=PAPER)
    d.text((212, 530), "I earned it.”", font=font(IS, 128), fill=RED)
    d.text((220, 720), "JEAN-ANN PANTON  ·  FORMER SSL WEALTH ADVISER", font=font(MM, 22, 600), fill=PAPER)
    d.text((220, 756), "Charged Feb 17, 2023. Not convicted; trial set for Feb 2027.", font=font(MM, 18, 400), fill=STEEL)
    d.text((W - 360, H - 60), "Source: JBN News, Jan 13 2023", font=font(MM, 15, 400), fill=STEEL)
    grain(bg, 5).save(out, quality=93)

frame_statement(sys.argv[1] if len(sys.argv) > 1 else f"{S}/style_A.jpg")
frame_quote(sys.argv[2] if len(sys.argv) > 2 else f"{S}/style_B.jpg")
