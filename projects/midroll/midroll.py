"""20 s mid-roll: subscribe + join the channel membership. Voice C VO (vo.wav), words.json for sync.
python3 midroll.py frames|audio|mux|all   (frames piped straight to ffmpeg)"""
import sys, json, math, glob, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = "/tmp/claude-0/s/851109951036/scratchpad/mr"
FD = "/home/user/YouTube-/tools/fonts"
OUT = f"{S}/midroll.mp4"
W, H, FPS = 1920, 1080, 30
END = 23.2
BG = (11, 11, 13); CREAM = (244, 238, 226); ACC = (64, 112, 255); MUTE = (150, 146, 140)

_fc = {}
def F(size, w="Bold", fam="brico"):
    k = (size, w, fam)
    if k not in _fc:
        if fam == "brico":
            f = ImageFont.truetype(f"{FD}/BricolageGrotesque[opsz,wdth,wght].ttf", size); f.set_variation_by_name(w)
        elif fam == "mono":
            f = ImageFont.truetype(f"{FD}/MartianMono[wdth,wght].ttf", size)
        elif fam == "serif":
            f = ImageFont.truetype(f"{FD}/InstrumentSerif-Italic.ttf", size)
        _fc[k] = f
    return _fc[k]

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def eio(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def ramp(t, a, d): return ease((t - a) / d)

WD = {}
for w in json.load(open(f"{S}/words.json")):
    WD.setdefault(w["w"].strip(".,?!").lower(), []).append(w["s"])
def at(word, i=0): return WD[word][i]

# ---------------------------------------------------------------- assets
TH = [Image.open(f).convert("RGB").resize((480, 270), Image.LANCZOS) for f in sorted(glob.glob(f"{S}/th/*.jpg"))]
def make_wall():
    cols, rows, g = 7, 5, 18
    wall = Image.new("RGB", (cols * (480 + g), rows * (270 + g)), BG)
    k = 0
    for r in range(rows):
        for c in range(cols):
            wall.paste(TH[(k * 5) % len(TH)], (c * (480 + g) + (r % 2) * 120, r * (270 + g))); k += 1
    return wall
WALL = make_wall()
WALL_D = Image.blend(WALL, Image.new("RGB", WALL.size, BG), 0.62).filter(ImageFilter.GaussianBlur(3))
WALL_B = Image.blend(WALL, Image.new("RGB", WALL.size, BG), 0.8).filter(ImageFilter.GaussianBlur(14))
AV = Image.open(f"{S}/avatar.jpg").convert("RGB")
def avatar(d):
    a = AV.resize((d, d), Image.LANCZOS); m = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d * 4, d * 4), 255); a.putalpha(m.resize((d, d), Image.LANCZOS)); return a

def wall_bg(t, variant="d", zoom=1.0):
    src = WALL_D if variant == "d" else WALL_B
    ww, wh = int(W / zoom), int(H / zoom)
    x = int(60 + t * 38) % (src.width - ww - 1); y = int(40 + t * 9) % (src.height - wh - 1)
    return src.crop((x, y, x + ww, y + wh)).resize((W, H), Image.BILINEAR)

def vignette():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.55 * (((x - W / 2) / (W / 2)) ** 2 * 0.6 + ((y - H / 2) / (H / 2)) ** 2 * 0.8)
    return np.clip(v, 0, 1)[..., None]
VIG = vignette()

def text(d, xy, s, font, fill, anchor="la", alpha=1.0):
    if alpha <= 0: return
    c = tuple(int(v) for v in fill) + (int(255 * min(1, alpha)),)
    d.text(xy, s, font=font, fill=c, anchor=anchor)

def rise_text(im, xy, s, font, fill, t0, t, anchor="la", dist=40, dur=0.45):
    """Clean modern entrance: fade + slide up + slight unblur."""
    p = ramp(t, t0, dur)
    if p <= 0: return
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    text(d, (xy[0], xy[1] + dist * (1 - p)), s, font, fill, anchor, p)
    if p < 0.6: lay = lay.filter(ImageFilter.GaussianBlur(4 * (1 - p / 0.6)))
    im.alpha_composite(lay)

def cursor(im, x, y, press=0.0):
    s = 1.6 * (1 - 0.12 * press)
    pts = [(0, 0), (0, 25), (6, 19), (11, 30), (15, 28), (10, 18), (18, 18)]
    P = [(x + px * s, y + py * s) for px, py in pts]
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([(px + 3, py + 4) for px, py in P], fill=(0, 0, 0, 110))
    lay = lay.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(lay)
    d.polygon(P, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2)
    im.alpha_composite(lay)

def ripple(im, x, y, t, t0):
    p = (t - t0) / 0.5
    if not 0 <= p <= 1: return
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = 10 + 70 * ease(p); a = int(150 * (1 - p))
    d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 255, a), width=4)
    im.alpha_composite(lay)

def path(t, pts):
    """pts: [(t, x, y)], eased between keyframes."""
    if t <= pts[0][0]: return pts[0][1:]
    for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
        if t <= t1:
            p = eio((t - t0) / (t1 - t0)); return (x0 + (x1 - x0) * p, y0 + (y1 - y0) * p)
    return pts[-1][1:]

def bell_icon(d, cx, cy, s, col):
    d.pieslice((cx - s, cy - s, cx + s, cy + s * 1.2), 180, 360, fill=col)
    d.rectangle((cx - s, cy, cx + s, cy + s * 0.55), fill=col)
    d.rounded_rectangle((cx - s * 1.25, cy + s * 0.5, cx + s * 1.25, cy + s * 0.75), s * 0.1, fill=col)
    d.ellipse((cx - s * 0.28, cy + s * 0.75, cx + s * 0.28, cy + s * 1.2), fill=col)

def lock_icon(d, cx, cy, s, col):
    d.arc((cx - s * 0.6, cy - s * 1.25, cx + s * 0.6, cy - s * 0.05), 180, 360, fill=col, width=max(2, int(s * 0.22)))
    d.line((cx - s * 0.6, cy - s * 0.65, cx - s * 0.6, cy - s * 0.1), fill=col, width=max(2, int(s * 0.22)))
    d.line((cx + s * 0.6, cy - s * 0.65, cx + s * 0.6, cy - s * 0.1), fill=col, width=max(2, int(s * 0.22)))
    d.rounded_rectangle((cx - s, cy - s * 0.2, cx + s, cy + s * 1.1), s * 0.22, fill=col)

# ---------------------------------------------------------------- channel bar (YouTube-style row, enlarged)
def channel_bar(im, t, cx, cy, sc, sub_on, join_hl=0.0, alpha=1.0):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    av = avatar(int(96 * sc)); x0 = int(cx - 530 * sc)
    lay.alpha_composite(av, (x0, int(cy - 48 * sc)))
    text(d, (x0 + 120 * sc, cy - 10 * sc), "The Erin Brown", F(int(44 * sc), "Bold"), (241, 241, 241), "ls")
    text(d, (x0 + 120 * sc, cy + 34 * sc), "37.6K subscribers", F(int(28 * sc), "Regular"), (170, 170, 170), "ls")
    # Join (outlined pill)
    jx, jw = x0 + 640 * sc, 150 * sc
    jcol = tuple(int(a + (b - a) * join_hl) for a, b in zip((39, 39, 39), (80, 80, 80)))
    d.rounded_rectangle((jx, cy - 34 * sc, jx + jw, cy + 34 * sc), 34 * sc, fill=jcol + (255,), outline=(110, 110, 110, 255), width=max(1, int(2 * sc)))
    text(d, (jx + jw / 2, cy), "Join", F(int(30 * sc), "SemiBold"), (241, 241, 241), "mm")
    # Subscribe / Subscribed
    sx = jx + jw + 22 * sc
    if sub_on < 1:
        sw = 230 * sc
        d.rounded_rectangle((sx, cy - 34 * sc, sx + sw, cy + 34 * sc), 34 * sc, fill=(241, 241, 241, 255))
        text(d, (sx + sw / 2, cy), "Subscribe", F(int(30 * sc), "SemiBold"), (15, 15, 15), "mm")
    else:
        sw = 270 * sc
        d.rounded_rectangle((sx, cy - 34 * sc, sx + sw, cy + 34 * sc), 34 * sc, fill=(39, 39, 39, 255))
        bell_icon(d, sx + 46 * sc, cy - 6 * sc, 13 * sc, (241, 241, 241, 255))
        text(d, (sx + 160 * sc, cy), "Subscribed", F(int(30 * sc), "SemiBold"), (241, 241, 241), "mm")
    if alpha < 1: lay.putalpha(lay.split()[-1].point(lambda v: int(v * alpha)))
    im.alpha_composite(lay)
    return dict(join=(jx + jw / 2, cy), sub=(sx + 115 * sc, cy))

# ---------------------------------------------------------------- scenes
T_SUB = at("subscribe") + 0.1                       # click lands on "subscribe button"
T_TRACK, T_UNLIKE = at("track"), at("unlike")
T_UNH, T_KEEP, T_WONT = at("everybody"), at("keep"), at("like")
T_CENS0, T_CENS = at("and", 1) - 0.15, at("censored")
T_VID, T_MEM = at("videos"), at("members")
T_JOIN0 = at("tap") - 0.35; T_JOIN = at("join"); T_PICK = at("pick"); T_IT = at("that's")
SC = [0, T_TRACK - 0.3, T_UNH - 0.25, T_CENS0, T_VID - 0.3, T_JOIN0, END]

def scene_sub(t):
    im = wall_bg(t, "b").convert("RGBA")
    a = ramp(t, 0, 0.35)
    p = ramp(t, 0.0, 0.6)
    sc = 1.55 + 0.05 * t / 3
    pts = channel_bar(im, t, W / 2, H / 2 + 40, sc, 1 if t >= T_SUB else 0, alpha=a)
    rise_text(im, (W / 2, H / 2 - 170), "NOT SUBSCRIBED YET?", F(40, "Medium", "mono"), MUTE, 0.15, t, "mm", 20)
    sx, sy = pts["sub"]
    cx, cy = path(t, [(0.5, W + 80, H + 80), (T_SUB - 0.1, sx + 10, sy + 6)])
    press = 1 if T_SUB - 0.05 <= t <= T_SUB + 0.08 else 0
    ripple(im, sx + 10, sy + 6, t, T_SUB)
    if t >= T_SUB + 0.35:   # bell confirmation
        q = ramp(t, T_SUB + 0.35, 0.3)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        text(d, (W / 2, H / 2 + 190), "and turn the bell on", F(46, "Regular", "serif"), CREAM, "mm", q)
        im.alpha_composite(lay)
    cursor(im, cx, cy, press)
    return im

def scene_brand(t):
    im = wall_bg(t, "d", 1.05 + 0.02 * (t - SC[1])).convert("RGBA")
    shade = Image.new("RGBA", im.size, (8, 8, 10, 120)); im.alpha_composite(shade)
    rise_text(im, (W / 2, 330), "A TRACK & FIELD CHANNEL", F(44, "Medium", "mono"), MUTE, T_TRACK - 0.1, t, "mm", 20)
    rise_text(im, (W / 2, 520), "Unlike any", F(190, "ExtraBold"), CREAM, T_UNLIKE - 0.05, t, "mm", 60)
    rise_text(im, (W / 2, 720), "other.", F(230, "Regular", "serif"), ACC, at("other") - 0.05, t, "mm", 60)
    return im

def rgb_split(im, amt):
    if amt < 0.5: return im
    r, g, b, a = im.split(); o = int(amt)
    r = r.transform(r.size, Image.AFFINE, (1, 0, -o, 0, 1, 0)); b = b.transform(b.size, Image.AFFINE, (1, 0, o, 0, 1, 0))
    return Image.merge("RGBA", (r, g, b, a))

def scene_unhinged(t):
    im = Image.new("RGBA", (W, H), BG + (255,))
    lt = t - SC[2]
    z = 1 + 0.04 * lt
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tu = at("unhinged")
    p = ramp(t, tu - 0.05, 0.35)
    if t >= at("everybody"):
        text(d, (W / 2, 300), "EVERYBODY KNOW", F(44, "Medium", "mono"), MUTE, "mm", ramp(t, at("everybody"), 0.3))
    if p > 0:
        f = F(int(260 * z), "ExtraBold")
        text(d, (W / 2, 520), "UNHINGED.", f, CREAM, "mm", p)
    if t >= T_KEEP - 0.05:
        q = ramp(t, T_KEEP - 0.05, 0.4)
        text(d, (W / 2, 760), "I keep it real", F(120, "Regular", "serif"), ACC, "mm", q)
    if t >= T_WONT:
        text(d, (W / 2, 880), "like no other creator in this space.", F(46, "Medium"), CREAM, "mm", ramp(t, T_WONT, 0.35))
    g = 0
    for gt in (tu - 0.05, tu + 0.5):
        if gt <= t <= gt + 0.18: g = 22 * (1 - (t - gt) / 0.18)
    lay = rgb_split(lay, g)
    im.alpha_composite(lay)
    return im

def scene_censored(t):
    im = wall_bg(t, "d").convert("RGBA")
    im.alpha_composite(Image.new("RGBA", im.size, (8, 8, 10, 150)))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # redaction bars sweeping across the thumbnail wall
    rng = np.random.default_rng(3)
    for i in range(9):
        y = 80 + i * 112; t0 = T_CENS - 0.6 + i * 0.07; p = ramp(t, t0, 0.45)
        if p > 0:
            x0 = rng.integers(-200, 600); wdt = rng.integers(500, 1100)
            d.rectangle((x0, y, x0 + wdt * p, y + 62), fill=(0, 0, 0, 235))
    im.alpha_composite(lay)
    rise_text(im, (W / 2, 420), "KEEPING IT REAL", F(44, "Medium", "mono"), MUTE, T_CENS0 + 0.1, t, "mm", 20)
    f = F(150, "ExtraBold"); fs = F(150, "Regular", "serif"); dd = ImageDraw.Draw(im)
    w1 = dd.textlength("gets ", font=fs); w2 = dd.textlength("CENSORED", font=f); x1 = (W - w1 - w2) / 2
    rise_text(im, (x1, 600), "gets ", fs, CREAM, at("gets") - 0.05, t, "ls", 50)
    rise_text(im, (x1 + w1, 600), "CENSORED", f, CREAM, at("stuff"), t, "ls", 50)
    # the word itself gets redacted
    p = ramp(t, T_CENS + 0.45, 0.3)
    if p > 0:
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        bx0 = x1 + w1 - 14; d.rectangle((bx0, 478, bx0 + (w2 + 80) * p, 632), fill=(5, 5, 6, 255))
        im.alpha_composite(lay)
    return im

def scene_members(t):
    im = Image.new("RGBA", (W, H), (15, 15, 15, 255)); d = ImageDraw.Draw(im)
    lt = t - SC[4]
    # channel tabs
    tabs = ["Home", "Videos", "Shorts", "Live", "Playlists", "Members"]
    x = 170; tx = {}
    for s in tabs:
        f = F(34, "SemiBold"); w = d.textlength(s, font=f); tx[s] = (x, w)
        col = (241, 241, 241) if (s == "Members" and t >= T_MEM) else (170, 170, 170)
        text(d, (x, 120), s, f, col, "ls"); x += w + 70
    d.line((150, 150, W - 150, 150), fill=(60, 60, 60), width=2)
    if t >= T_MEM - 0.1:
        mx, mw = tx["Members"]; p = ramp(t, T_MEM - 0.1, 0.35)
        d.rectangle((mx, 144, mx + mw * p, 150), fill=(241, 241, 241))
    # grid of members-only videos (locked)
    tw, th, g = 500, 281, 46; gx = (W - (3 * tw + 2 * g)) / 2
    for i in range(6):
        r, c = divmod(i, 3); x0 = gx + c * (tw + g); y0 = 210 + r * (th + 120)
        p = ramp(t, SC[4] + 0.05 + i * 0.08, 0.45)
        if p <= 0: continue
        thumb = TH[(i * 3 + 2) % len(TH)].resize((tw, th))
        bl = ramp(t, T_VID + 0.4 + i * 0.05, 0.5)
        if bl > 0: thumb = Image.blend(thumb, thumb.filter(ImageFilter.GaussianBlur(18)), bl)
        tl = Image.new("RGBA", (tw, th + 90), (0, 0, 0, 0)); m = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, tw, th), 22, fill=255); tl.paste(thumb, (0, 0), m)
        td = ImageDraw.Draw(tl)
        if bl > 0:
            ov = Image.new("RGBA", (tw, th), (0, 0, 0, int(90 * bl))); tl.alpha_composite(ov)
            td = ImageDraw.Draw(tl); lock_icon(td, tw / 2, th / 2 - 8, 26, (255, 255, 255, int(255 * bl)))
        q = ramp(t, at("they") + i * 0.09, 0.3)
        if q > 0:   # YouTube "Members only" badge
            f = F(24, "SemiBold"); bw = td.textlength("Members only", font=f) + 34
            td.rounded_rectangle((0, th + 18, bw, th + 58), 8, fill=(43, 166, 64, int(255 * q)))
            text(td, (17, th + 38), "Members only", f, (255, 255, 255), "lm", q)
        else:
            td.rounded_rectangle((0, th + 22, 300, th + 42), 8, fill=(50, 50, 50, 255))
        tl.putalpha(tl.split()[-1].point(lambda v: int(v * p)))
        im.alpha_composite(tl, (int(x0), int(y0 + 30 * (1 - p))))
    rise_text(im, (W - 160, 70), "THE VIDEOS I CAN'T POST PUBLIC", F(30, "Medium", "mono"), MUTE, T_VID, t, "rs", 15)
    return im

def scene_join(t):
    im = wall_bg(t, "b").convert("RGBA")
    pts = channel_bar(im, t, W / 2, 300, 1.35, 1, join_hl=1 if T_JOIN - 0.05 <= t <= T_JOIN + 0.4 else 0, alpha=ramp(t, SC[5], 0.3))
    jx, jy = pts["join"]
    ripple(im, jx, jy, t, T_JOIN)
    # membership sheet slides up
    p = ramp(t, T_JOIN + 0.12, 0.45)
    cards = []
    if p > 0:
        py = H - (H - 430) * p
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((260, py, W - 260, py + 760), 34, fill=(33, 33, 33, 250))
        lay.alpha_composite(avatar(64), (310, int(py + 40)))
        text(d, (395, py + 85), "Join The Erin Brown", F(40, "Bold"), (241, 241, 241), "ls")
        text(d, (395, py + 120), "Pick a level", F(26, "Regular"), (170, 170, 170), "ls")
        cw, chh, cg = 400, 330, 40; cx0 = (W - (3 * cw + 2 * cg)) / 2
        sel = 1 if t >= T_PICK + 0.12 else -1
        for i in range(3):
            x0 = cx0 + i * (cw + cg); y0 = py + 175
            on = (i == sel)
            d.rounded_rectangle((x0, y0, x0 + cw, y0 + chh), 22, fill=(48, 48, 48, 255) if not on else (52, 58, 82, 255),
                                outline=(241, 241, 241, 255) if on else (70, 70, 70, 255), width=3 if on else 2)
            text(d, (x0 + 32, y0 + 60), f"Level {i + 1}", F(38, "Bold"), (241, 241, 241), "ls")
            lock_icon(d, x0 + 44, y0 + 120, 13, (170, 170, 170, 255))
            text(d, (x0 + 74, y0 + 132), "Members-only videos", F(24, "Regular"), (200, 200, 200), "ls")
            text(d, (x0 + 74, y0 + 176), "Loyalty badges", F(24, "Regular"), (200, 200, 200), "ls")
            bt = on and t >= T_IT - 0.05
            d.rounded_rectangle((x0 + 32, y0 + chh - 84, x0 + cw - 32, y0 + chh - 30), 27,
                                fill=(241, 241, 241, 255) if not bt else (43, 166, 64, 255))
            text(d, (x0 + cw / 2, y0 + chh - 57), "Joined" if bt else "Join", F(28, "SemiBold"), (15, 15, 15) if not bt else (255, 255, 255), "mm")
            cards.append((x0 + cw / 2, y0 + chh - 57, x0 + cw / 2, y0 + chh / 2))
        im.alpha_composite(lay)
    # cursor: join button -> level 2 card -> its Join button
    k = [(T_JOIN0 - 0.1, W * 0.75, H + 60), (T_JOIN - 0.08, jx + 8, jy + 6)]
    if cards:
        k += [(T_PICK + 0.1, cards[1][2], cards[1][3]), (T_IT - 0.12, cards[1][0] + 8, cards[1][1] + 6)]
    cx, cy = path(t, k)
    if cards: ripple(im, cards[1][2], cards[1][3], t, T_PICK + 0.12); ripple(im, cards[1][0] + 8, cards[1][1] + 6, t, T_IT - 0.05)
    press = any(c - 0.05 <= t <= c + 0.08 for c in (T_JOIN, T_PICK + 0.12, T_IT - 0.05))
    cursor(im, cx, cy, 1 if press else 0)
    # end card
    e = ramp(t, at("it", 2) + 0.35, 0.4) if len(WD.get("it", [])) > 2 else ramp(t, T_IT + 0.5, 0.4)
    if e > 0:
        lay = Image.new("RGBA", im.size, (10, 10, 12, int(250 * e))); d = ImageDraw.Draw(lay)
        lay.alpha_composite(avatar(150), (W // 2 - 75, 250))
        text(d, (W / 2, 500), "The Erin Brown", F(78, "ExtraBold"), CREAM, "mm", e)
        text(d, (W / 2, 590), "All I can do is keep it real.", F(54, "Regular", "serif"), ACC, "mm", e)
        f = F(36, "SemiBold")
        d.rounded_rectangle((W / 2 - 330, 690, W / 2 - 20, 760), 35, fill=(241, 241, 241, int(255 * e)))
        text(d, (W / 2 - 175, 725), "Subscribe", f, (15, 15, 15), "mm", e)
        d.rounded_rectangle((W / 2 + 20, 690, W / 2 + 330, 760), 35, fill=(39, 39, 39, int(255 * e)), outline=(120, 120, 120, int(255 * e)), width=2)
        text(d, (W / 2 + 175, 725), "Join", f, (241, 241, 241), "mm", e)
        im.alpha_composite(lay)
    return im

SCENES = [scene_sub, scene_brand, scene_unhinged, scene_censored, scene_members, scene_join]

def frame(t):
    i = max(k for k in range(len(SCENES)) if t >= SC[k])
    im = SCENES[i](t)
    # soft cross-blur into each new scene (0.25 s)
    if i > 0 and t - SC[i] < 0.25:
        prev = SCENES[i - 1](SC[i] - 0.001); p = eio((t - SC[i]) / 0.25)
        bl = prev.filter(ImageFilter.GaussianBlur(10 * p))
        im = Image.blend(bl, im, p)
    a = np.asarray(im.convert("RGB")).astype(np.float32) * VIG
    return np.clip(a, 0, 255).astype(np.uint8)

def frames(t_list=None):
    if t_list:
        for t in t_list: Image.fromarray(frame(t)).save(f"{S}/prev_{t:05.2f}.jpg", quality=90)
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", f"{S}/pic.mp4"], stdin=subprocess.PIPE)
    n = int(END * FPS)
    for k in range(n):
        p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait()

# ---------------------------------------------------------------- audio
SR = 48000
def synth(kind):
    n = int(SR * 0.4); tt = np.arange(n) / SR
    if kind == "click":
        x = np.random.default_rng(1).normal(0, 1, n) * np.exp(-tt * 420) + 0.6 * np.sin(2 * np.pi * 3200 * tt) * np.exp(-tt * 300)
    elif kind == "pop":
        f = 520 + 900 * np.exp(-tt * 40); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28)
    else:  # bell
        x = (np.sin(2 * np.pi * 1318 * tt) + 0.5 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt * 9)
    return (x / np.abs(x).max() * 0.6).astype(np.float32)

def audio():
    L = int(END * SR)
    def load(f, vol=1.0):
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
        return a * vol
    mix = np.zeros(L, np.float32)
    def put(x, t, vol=1.0):
        i = int(t * SR); x = x[: max(0, L - i)]; mix[i:i + len(x)] += x * vol
    vo = load(f"{S}/vo.wav"); put(vo, 0)
    # music: ducked under the voice (envelope from VO energy)
    mu = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{S}/music.mp3", "-af", "atempo=0.95", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)[:L]; mu = np.pad(mu, (0, L - len(mu)))
    env = np.convolve(np.abs(np.pad(vo, (0, L - len(vo)))), np.ones(int(SR * 0.25)) / (SR * 0.25), "same")
    duck = np.where(env > 0.01, 0.17, 0.42).astype(np.float32)
    duck = np.convolve(duck, np.ones(int(SR * 0.3)) / (SR * 0.3), "same")
    fade = np.clip((END - np.arange(L) / SR) / 0.8, 0, 1); mix += mu * duck * fade
    SFX = "/home/user/YouTube-/projects/jerome-young/sfx"
    clicks = [T_SUB, T_JOIN, T_PICK + 0.12, T_IT - 0.05]
    for c in clicks: put(synth("click"), c, 0.55)
    put(synth("bell"), T_SUB + 0.35, 0.18)
    put(load(f"{SFX}/whoosh1.mp3"), SC[1] - 0.25, 0.22)
    put(load(f"{SFX}/glitch.mp3"), at("unhinged") - 0.05, 0.22)
    put(load(f"{SFX}/boom.mp3"), at("unhinged") - 0.05, 0.25)
    put(load(f"{SFX}/marker.mp3"), T_CENS + 0.45, 0.4)
    put(load(f"{SFX}/whoosh3.mp3"), SC[4] - 0.25, 0.2)
    put(synth("pop"), at("they"), 0.25)
    put(synth("pop"), T_JOIN + 0.15, 0.2)
    put(load(f"{SFX}/riser.mp3")[: int(SR * 1.2)], END - 2.4, 0.12)
    mix = np.tanh(mix * 1.1) / 1.1
    (mix * 0.95).astype(np.float32).tofile(f"{S}/mix.f32")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{S}/mix.f32",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", str(SR), "-ac", "2", f"{S}/mix.wav"], check=True)

def mux():
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/pic.mp4", "-i", f"{S}/mix.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                    "-shortest", "-movflags", "+faststart", OUT], check=True)
    print("wrote", OUT)

if __name__ == "__main__":
    st = sys.argv[1:] or ["all"]
    if st[0] == "prev": frames([float(x) for x in st[1:]])
    if st[0] in ("frames", "all"): frames()
    if st[0] in ("audio", "all"): audio()
    if st[0] in ("mux", "all"): mux()
