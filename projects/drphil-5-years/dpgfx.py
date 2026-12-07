"""Dr. Phil 5-years vertical: visual identity "the receipt".
Instrument Serif (headlines, quotes, captions) + Martian Mono (ledger numbers, tags). Ink/cream base,
money green for what he earned, Dr. Phil red only for Dr. Phil's words and his estimate. Hairline ledger rules,
dotted leaders, figures that roll like a statement. Every element returns an RGBA layer for time t."""
import math, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/home/user/YouTube-/tools/fonts/"
PAPER = (242, 237, 228); INK = (12, 12, 11); GREEN = (104, 214, 146); RED = (232, 92, 80); DIM = (170, 164, 154)

_fc = {}
def serif(sz, it=False):
    k = ("s", sz, it)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + ("InstrumentSerif-Italic.ttf" if it else "InstrumentSerif-Regular.ttf"), int(sz))
    return _fc[k]
def mono(sz, wght=500):
    k = ("m", sz, wght)
    if k not in _fc:
        f = ImageFont.truetype(FD + "MartianMono[wdth,wght].ttf", int(sz)); f.set_variation_by_axes([wght, 100]); _fc[k] = f
    return _fc[k]

def ease(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def inout(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def seg(t, a, b): return min(max((t - a) / (b - a), 0.0), 1.0) if b > a else float(t >= a)
def life(t, dur, fin=0.5, fout=0.4): return ease(seg(t, 0, fin)) * (1 - inout(seg(t, dur - fout, dur)))
def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def shadow(im, r=14, op=0.6):
    a = im.getchannel("A").filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * op))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(a); sh.alpha_composite(im); return sh

def tracked(d, xy, text, font, fill, track=0.12, anchor="l"):
    sz = font.size; ws = [d.textlength(c, font=font) for c in text]; tw = sum(ws) + track * sz * (len(text) - 1)
    x, y = xy
    if anchor == "c": x -= tw / 2
    elif anchor == "r": x -= tw
    for c, w in zip(text, ws): d.text((x, y), c, font=font, fill=fill); x += w + track * sz
    return tw

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def alpha(im, k):
    if k >= 1: return im
    a = im.getchannel("A").point(lambda v: int(v * k)); im = im.copy(); im.putalpha(a); return im

# ---------------- captions ----------------
def load_words(path, t0=0.0, a=None, b=None, offset=0.0):
    """whisper json -> [(word, start, end)] on the video timeline. Tokens without a leading space join the previous word."""
    out = []
    for s in json.load(open(path)):
        for w in s["words"]:
            if a is not None and (w["s"] < a - 0.05 or w["s"] > b): continue
            st, en = w["s"] - (a or 0) + t0 + offset, w["e"] - (a or 0) + t0 + offset
            if out and not w["w"].startswith(" "): ww, s0, _ = out[-1]; out[-1] = (ww + w["w"], s0, en)
            else: out.append((w["w"].strip(), st, en))
    return out

CENSOR = {"ass": "a**", "shit": "sh*t", "shit!": "sh*t!", "shit.": "sh*t."}
def chunks(words, maxch=26):
    """group words into caption cards (<= 2 lines of ~maxch chars), break on sentence ends."""
    cards, cur = [], []
    for w in words:
        cur.append(w)
        txt = " ".join(x[0] for x in cur)
        if len(txt) > maxch * 2 - 6 or w[0][-1:] in ".?!" and len(txt) > 10:
            cards.append(cur); cur = []
    if cur: cards.append(cur)
    return cards

def caption(t, cards, y=1470, speaker=None, scol=PAPER, size=74):
    """card on screen from its first word start to next card start; spoken word full cream, the rest dimmed."""
    for i, c in enumerate(cards):
        s0 = c[0][1] - 0.08; s1 = (cards[i + 1][0][1] - 0.08) if i + 1 < len(cards) else c[-1][2] + 0.5
        if s0 <= t < s1: break
    else: return None
    im = layer(); d = ImageDraw.Draw(im); f = serif(size)
    words = [CENSOR.get(w[0].lower(), w[0]) for w in c]
    lines, cur = [], []
    for k, w in enumerate(words):
        test = " ".join(words[j] for j in cur + [k])
        if cur and d.textlength(test, font=f) > W - 150: lines.append(cur); cur = [k]
        else: cur.append(k)
    lines.append(cur)
    lh = size * 1.12; yy = y - (len(lines) - 1) * lh / 2
    k_in = ease(seg(t, s0, s0 + 0.18))
    if speaker:
        tracked(d, (W / 2, yy - size * 0.95), speaker, mono(22, 600), scol + (int(235 * k_in),), 0.22, "c")
    for ln in lines:
        txt = " ".join(words[j] for j in ln); x = W / 2 - d.textlength(txt, font=f) / 2
        for j in ln:
            w = words[j]; spoken = t >= c[j][1] - 0.04
            col = PAPER + (int((255 if spoken else 150) * k_in),)
            d.text((x, yy + (1 - k_in) * 10), w, font=f, fill=col); x += d.textlength(w + " ", font=f)
        yy += lh
    return shadow(im, 10, 0.85)

# ---------------- tags / titles / quotes ----------------
def stamp(t, dur, left, right="", col=PAPER):
    """top ledger stamp: mono tag + hairline, e.g. 'DR. PHIL SHOW  ·  2021'"""
    k = life(t, dur, 0.6, 0.4)
    if k <= 0: return None
    im = layer(); d = ImageDraw.Draw(im)
    tracked(d, (70, 150), left, mono(24, 600), col + (int(230 * k),), 0.2)
    if right: tracked(d, (W - 70, 150), right, mono(24, 400), DIM + (int(230 * k),), 0.2, "r")
    lw = (W - 140) * ease(seg(t, 0.1, 0.9)); d.line([(70, 194), (70 + lw, 194)], fill=col + (int(110 * k),), width=2)
    return shadow(im, 8, 0.7)

def headline(t, dur, kicker, lines, y=760, it=True, size=150, col=PAPER, kcol=GREEN):
    k = life(t, dur, 0.7, 0.5)
    if k <= 0: return None
    im = layer(); d = ImageDraw.Draw(im)
    tracked(d, (W / 2, y - 90), kicker, mono(26, 600), kcol + (int(240 * k),), 0.24, "c")
    f = serif(size, it)
    for i, ln in enumerate(lines):
        ki = ease(seg(t, 0.15 + 0.18 * i, 0.85 + 0.18 * i)) * (1 - inout(seg(t, dur - 0.4, dur)))
        d.text((W / 2, y + i * size * 0.98 + (1 - ki) * 40), ln, font=f, fill=col + (int(255 * ki),), anchor="mt")
    return shadow(im, 22, 0.8)

def quote(t, dur, text, who, col=PAPER, mark=RED, y=700, size=104):
    k = life(t, dur, 0.6, 0.45)
    if k <= 0: return None
    im = layer(); d = ImageDraw.Draw(im); f = serif(size, True)
    d.text((80, y - 150), "“", font=serif(260, True), fill=mark + (int(255 * k),))
    lines = wrap(d, text, f, W - 170); yy = y
    for i, ln in enumerate(lines):
        ki = ease(seg(t, 0.1 + 0.12 * i, 0.8 + 0.12 * i)) * (1 - inout(seg(t, dur - 0.45, dur)))
        d.text((85, yy + (1 - ki) * 30), ln, font=f, fill=col + (int(255 * ki),)); yy += size * 1.04
    kw = ease(seg(t, 0.5, 1.2)) * k
    d.line([(88, yy + 40), (88 + 90 * kw, yy + 40)], fill=mark + (int(255 * k),), width=3)
    tracked(d, (200, yy + 26), who, mono(24, 600), DIM + (int(255 * kw),), 0.22)
    return shadow(im, 20, 0.85)

def scrim(k, top=0.0, bottom=1.0, a=170):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = Image.new("L", (1, H))
    for y in range(H):
        v = y / H; g = 1.0 if top <= v <= bottom else 0.0
        px.putpixel((0, y), int(a * k * g))
    m = px.resize((W, H)).filter(ImageFilter.GaussianBlur(60)); im.putalpha(m); return im

def grad_bottom(k=1.0, start=0.62, a=210):
    m = Image.linear_gradient("L").resize((W, H)); m = m.point(lambda v: 0 if v < start * 255 else int(a * k * min(1, (v - start * 255) / ((1 - start) * 255 * 0.6))))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 255)); im.putalpha(m); return im

# ---------------- the ledger chart ----------------
ROWS = [("TIKTOK", "Creator Rewards", 10000), ("TIKTOK", "5 Minute Plus", 5200), ("YOUTUBE", "AdSense · 2.9M views", 6100)]
def money(v, cents=False): return "$" + (f"{v:,.2f}" if cents else f"{int(round(v)):,}")

def ledger(t, dur, row_t, total_t, cmp_t=None, years_t=None, fade_in=0.6):
    """row_t: start time (s, relative) of each row's count; total_t: total line; cmp_t: his-estimate comparison;
    years_t: '9 years in 30 days' line."""
    k = life(t, dur, fade_in, 0.5)
    if k <= 0: return None
    im = layer(); d = ImageDraw.Draw(im); A = lambda c, a=255: c + (int(a * k),)
    # paper card
    x0, x1 = 64, W - 64; y0 = 250
    tracked(d, (x0 + 8, y0), "STATEMENT  ·  NOVEMBER 2026", mono(24, 600), A(GREEN), 0.22)
    d.text((x0 + 4, y0 + 50), "One month.", font=serif(132, True), fill=A(PAPER))
    d.line([(x0 + 8, y0 + 214), (x1 - 8, y0 + 214)], fill=A(PAPER, 140), width=2)
    maxv = 10000; bar_w = x1 - x0 - 16; y = y0 + 260
    for i, (plat, prog, val) in enumerate(ROWS):
        st = row_t[i]; kr = ease(seg(t, st - 0.2, st + 0.35))
        if kr <= 0: y += 210; continue
        a = lambda c, al=255: c + (int(al * k * kr),)
        tracked(d, (x0 + 8, y), plat, mono(22, 600), a(DIM), 0.22)
        d.text((x0 + 6, y + 30), prog, font=serif(64), fill=a(PAPER))
        cnt = val * ease(seg(t, st, st + 1.1))
        d.text((x1 - 8, y + 34), money(cnt), font=mono(50, 500), fill=a(GREEN), anchor="ra")
        bw = bar_w * (val / maxv) * ease(seg(t, st + 0.05, st + 1.2))
        d.rectangle([x0 + 8, y + 120, x0 + 8 + bw, y + 132], fill=a(GREEN))
        d.line([(x0 + 8, y + 132), (x1 - 8, y + 132)], fill=a(PAPER, 50), width=1)
        y += 210
    # total
    kt = ease(seg(t, total_t - 0.2, total_t + 0.4))
    if kt > 0:
        a = lambda c, al=255: c + (int(al * k * kt),)
        for xx in range(x0 + 8, x1 - 8, 14): d.line([(xx, y - 10), (xx + 6, y - 10)], fill=a(PAPER, 150), width=2)
        tracked(d, (x0 + 8, y + 26), "TOTAL", mono(26, 700), a(PAPER), 0.24)
        d.text((x1 - 8, y + 2), money(21300 * ease(seg(t, total_t, total_t + 1.4))), font=mono(84, 700), fill=a(GREEN), anchor="ra")
        y += 150
    if cmp_t is not None:
        kc = ease(seg(t, cmp_t - 0.2, cmp_t + 0.4))
        if kc > 0:
            a = lambda c, al=255: c + (int(al * k * kc),)
            tracked(d, (x0 + 8, y), "HIS ESTIMATE  ·  DR. PHIL, 2021", mono(22, 600), a(RED), 0.2)
            d.text((x0 + 6, y + 30), "$100–200 a month", font=serif(56), fill=a(RED))
            y += 80
            full = bar_w; his = max(3, full * 200 / 21300)
            gw = full * ease(seg(t, cmp_t + 0.3, cmp_t + 1.6))
            d.rectangle([x0 + 8, y + 64, x0 + 8 + gw, y + 84], fill=a(GREEN))
            d.rectangle([x0 + 8, y + 104, x0 + 8 + his, y + 124], fill=a(RED))
            tracked(d, (x0 + 22 + his, y + 100), "← his number", mono(20, 500), a(RED, 220), 0.1)
            y += 170
    if years_t is not None:
        ky = ease(seg(t, years_t - 0.2, years_t + 0.5))
        if ky > 0:
            yrs = 8.9 * ease(seg(t, years_t, years_t + 1.2))
            d.text((W / 2, y + 10 + (1 - ky) * 20), f"{yrs:.1f} years", font=serif(118, True), fill=PAPER + (int(255 * k * ky),), anchor="mt")
            tracked(d, (W / 2, y + 150), "OF HIS ESTIMATE  ·  MADE IN 30 DAYS", mono(22, 600), GREEN + (int(240 * k * ky),), 0.22, "c")
    return shadow(im, 16, 0.6)

def statscard(t, dur, y=1180):
    """then-vs-now subscriber line under the old on-air stats screen"""
    k = life(t, dur, 0.6, 0.4)
    if k <= 0: return None
    im = layer(); d = ImageDraw.Draw(im)
    tracked(d, (90, y), "ON AIR, 2021", mono(22, 600), RED + (int(240 * k),), 0.22)
    d.text((90, y + 34), "2,280 subscribers", font=serif(70), fill=PAPER + (int(255 * k),))
    k2 = ease(seg(t, 1.6, 2.3)) * k
    tracked(d, (90, y + 150), "TODAY", mono(22, 600), GREEN + (int(240 * k2),), 0.22)
    d.text((90, y + 184), f"{int(37069 * ease(seg(t, 1.8, 3.2))):,} subscribers", font=serif(70), fill=PAPER + (int(255 * k2),))
    return shadow(im, 14, 0.8)
