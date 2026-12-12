"""Jerome Young visual identity: "THE SEALED TRANSCRIPT" (12 Dec 2026).
Story: a positive test kept secret, a name blacked out, an appeal heard behind closed doors, sworn testimony years later.
Motif: a hearing transcript. Every graphic sits on a line-numbered margin (1, 2, 3 ... like a court reporter's page);
the name is a black bar with a thin brass edge that slides off to reveal it; quotes are set as Q. / A. testimony;
chapter cards are transcript pages ("Page 04") with the title typed on numbered lines.
Type: Instrument Serif (display + quotes), Martian Mono (line numbers, page heads, dates), Bricolage Grotesque (data).
Palette: night ink, cold paper white, medal brass (the medals he cost people), one oxblood for "positive"/"banned"."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
F = "/home/user/YouTube-/tools/fonts/"
INK = (12, 15, 22); PAPER = (233, 236, 239); BRASS = (190, 152, 92); OX = (150, 36, 44); DIM = (120, 128, 140); BAR = (6, 6, 8)
W, H = 1920, 1080
_fc = {}
def _f(name, sz, var=None):
    k = (name, int(sz), var)
    if k not in _fc:
        f = ImageFont.truetype(F + name, int(sz))
        if var:
            try: f.set_variation_by_axes(var)
            except Exception: pass
        _fc[k] = f
    return _fc[k]
def disp(sz): return _f("InstrumentSerif-Regular.ttf", sz)
def ital(sz): return _f("InstrumentSerif-Italic.ttf", sz)
def mono(sz, wt=420): return _f("MartianMono[wdth,wght].ttf", sz, (100, wt))
def data(sz, wt=600): return _f("BricolageGrotesque[opsz,wdth,wght].ttf", sz, (48, 90, wt))

def fit(im):
    im = im.convert("RGB")
    return im if im.size == (W, H) else fill43(im) if abs(im.width / im.height - 16 / 9) > 0.05 else im.resize((W, H), Image.LANCZOS)

def grade(im):
    """crisp modern grade: contrast, cool-ink shadows, clean whites (no grain, no vintage)"""
    a = np.asarray(fit(im)).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 1.12 + 0.5, 0, 1)
    l = a.mean(2, keepdims=True); sh = (1 - l) ** 2
    a = a + sh * np.array([-0.025, -0.01, 0.025])
    s = a.mean(2, keepdims=True); a = s + (a - s) * 0.92
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

def fill43(im):
    """4:3 broadcast frame -> 16:9: crop the pillarbox, scale to width, keep the upper-middle"""
    im = im.convert("RGB"); w, h = im.size
    a = np.asarray(im).astype(np.int32).sum(2); cols = np.where(a.mean(0) > 30)[0]
    if len(cols) and cols[-1] - cols[0] < w * 0.9: im = im.crop((cols[0] + 2, 0, cols[-1] - 2, h)); w = im.width
    nh = int(w * 9 / 16); y0 = int((h - nh) * 0.35)
    return im.crop((0, y0, w, y0 + nh)).resize((W, H), Image.LANCZOS)

def shade(im, side="bottom", s=0.75, frac=0.45):
    w, h = im.size; a = np.asarray(im.convert("RGB")).astype(np.float32)
    if side == "bottom": g = np.clip((np.arange(h) - h * (1 - frac)) / (h * frac), 0, 1)[:, None, None]
    elif side == "left": g = np.clip(1 - np.arange(w) / (w * frac), 0, 1)[None, :, None]
    else: g = np.ones((1, 1, 1))
    a = INK + (a - INK) * (1 - s * g ** 1.3)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def margin(d, x, y0, n, lh, a=150, start=1):
    """court-reporter line numbers + the double margin rule"""
    for i in range(n): d.text((x - 22, y0 + i * lh + lh / 2), str(start + i), font=mono(20), fill=DIM + (a,), anchor="rm")
    d.line([x, y0 - 10, x, y0 + n * lh], fill=PAPER + (int(a * 0.6),), width=1)
    d.line([x + 6, y0 - 10, x + 6, y0 + n * lh], fill=PAPER + (int(a * 0.6),), width=1)

def redact(d, box, k=1.0):
    """black redaction bar with a brass hairline; k = how much of it is still covering (1 full, 0 gone, slides right)"""
    x0, y0, x1, y1 = box
    if k <= 0: return
    xs = x1 - (x1 - x0) * k
    d.rectangle([xs, y0, x1, y1], fill=BAR + (255,))
    d.line([xs, y0, x1, y0], fill=BRASS + (200,), width=2); d.line([xs, y1, x1, y1], fill=BRASS + (200,), width=2)

def lower_third(im, name, role, k=1.0, line0=12):
    """name typed on two numbered transcript lines; redaction bar slides off the name (k = bar coverage)"""
    im = im.copy(); d = ImageDraw.Draw(im, "RGBA")
    f1, f2 = disp(84), mono(26)
    tw = max(d.textlength(name, font=f1), d.textlength(role, font=f2)) + 40
    x, y = 170, H - 270; lh = 92
    im = shade(im, "bottom", 0.7, 0.42); im = shade(im, "left", 0.45, 0.5); d = ImageDraw.Draw(im, "RGBA")
    margin(d, x, y, 2, lh, 190, line0)
    d.text((x + 34, y + 2), name, font=f1, fill=PAPER)
    d.text((x + 34, y + lh + 34), role, font=f2, fill=BRASS)
    nb = d.textbbox((x + 34, y + 2), name, font=f1)
    redact(d, (nb[0] - 8, nb[1] - 6, nb[2] + 10, nb[3] + 8), k)
    return im

def chapter_card(num, title, sub):
    """a transcript page: page head, numbered lines, title typed on line 7"""
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im, "RGBA")
    g = Image.new("RGB", (W, H), (0, 0, 0)); gd = ImageDraw.Draw(g); gd.ellipse([W * 0.15, -H * 0.3, W * 0.85, H * 0.8], fill=(26, 32, 44))
    im = Image.fromarray(np.clip(np.asarray(im).astype(np.int16) + np.asarray(g.filter(ImageFilter.GaussianBlur(160))), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
    x = 420; y0 = 150; lh = 62; n = 13
    margin(d, x, y0, n, lh, 120)
    for i in range(n): d.line([x + 40, y0 + i * lh + lh - 6, W - 360, y0 + i * lh + lh - 6], fill=PAPER + (14,), width=1)
    d.text((x + 40, 90), f"PAGE {num:02d}", font=mono(24, 500), fill=BRASS, anchor="lm")
    d.text((W - 360, 90), "SEALED", font=mono(24, 500), fill=DIM, anchor="rm")
    d.text((x + 40, y0 + 5 * lh + 10), title, font=disp(128), fill=PAPER, anchor="ls")
    d.text((x + 44, y0 + 7 * lh - 6), sub, font=ital(52), fill=DIM, anchor="ls")
    return im

def testimony(bg, about, a, who):
    """real words set as testimony: a bracketed context line (never a made-up question) + A. answer, numbered lines"""
    b = grade(bg).filter(ImageFilter.GaussianBlur(14)); im = shade(b, "none", 0.80); d = ImageDraw.Draw(im, "RGBA")
    x = 300; y0 = 280; lh = 74; f = ital(60)
    out, cur = [], ""
    for w_ in a.split():
        s_ = (cur + " " + w_).strip()
        if d.textlength(s_, font=f) > 1240 and cur: out.append(cur); cur = w_
        else: cur = s_
    out.append(cur); n = len(out) + 1
    margin(d, x, y0, n, lh, 170, 4)
    d.text((x + 40, y0 - 90), who, font=mono(24, 500), fill=BRASS)
    d.text((x + 40, y0 + lh / 2), "[" + about + "]", font=mono(26), fill=DIM, anchor="lm")
    y = y0 + lh
    for i, l in enumerate(out):
        if i == 0: d.text((x + 40, y + 8), "A.", font=mono(30, 600), fill=BRASS)
        d.text((x + 130, y + i * lh), l, font=f, fill=PAPER)
    return im

def quote(bg, text, who):
    """on-screen quote: italic serif on numbered lines, left side, picture kept sharp on the right"""
    b = grade(bg); bl = shade(b.filter(ImageFilter.GaussianBlur(12)), "none", 0.6)
    m = Image.fromarray((np.clip(1 - np.arange(W) / (W * 0.62), 0, 1) ** 0.7 * 255).astype(np.uint8)[None, :].repeat(H, 0))
    im = shade(Image.composite(bl, b, m), "left", 0.65, 0.7); d = ImageDraw.Draw(im, "RGBA")
    f = ital(66); lines, cur = [], ""
    for w_ in text.split():
        s = (cur + " " + w_).strip()
        if d.textlength(s, font=f) > 860 and cur: lines.append(cur); cur = w_
        else: cur = s
    lines.append(cur); lh = 82
    y0 = H / 2 - len(lines) * lh / 2 - 20; x = 190
    margin(d, x, y0, len(lines) + 1, lh, 170)
    for i, l in enumerate(lines): d.text((x + 40, y0 + i * lh + 4), l, font=f, fill=PAPER)
    d.text((x + 40, y0 + len(lines) * lh + 30), who, font=mono(24, 500), fill=BRASS)
    return im

def ledger(bg, title, rows):
    """docket ledger: date | event | status, one numbered line each; status 'positive'/'banned' in oxblood"""
    im = shade(grade(bg).filter(ImageFilter.GaussianBlur(16)), "none", 0.84); d = ImageDraw.Draw(im, "RGBA")
    x = 260; y0 = 260; lh = 96
    d.text((x + 40, 150), title, font=disp(78), fill=PAPER)
    margin(d, x, y0, len(rows), lh, 160)
    for i, (dt, ev, st) in enumerate(rows):
        y = y0 + i * lh + lh / 2
        d.text((x + 40, y), dt, font=mono(28, 500), fill=DIM, anchor="lm")
        d.text((x + 380, y), ev, font=data(42, 560), fill=PAPER, anchor="lm")
        col = OX if st.lower() in ("positive", "banned", "stripped", "hidden") else BRASS
        tw = d.textlength(st.upper(), font=mono(24, 600))
        d.rectangle([W - 300 - tw - 24, y - 24, W - 300, y + 24], outline=col + (255,), width=2)
        d.text((W - 300 - 12, y), st.upper(), font=mono(24, 600), fill=col, anchor="rm")
        d.line([x + 40, y0 + (i + 1) * lh - 4, W - 300, y0 + (i + 1) * lh - 4], fill=PAPER + (22,), width=1)
    return im

def date_tag(im, date, place):
    """top-left transcript head: date and place in mono, brass tick"""
    im = im.copy(); d = ImageDraw.Draw(im, "RGBA")
    d.line([96, 76, 96, 128], fill=BRASS, width=3)
    d.text((116, 86), date, font=mono(26, 520), fill=PAPER)
    d.text((116, 120), place, font=mono(20), fill=(200, 204, 210))
    return im
