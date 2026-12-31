"""~35 s commercial (v2: the rawest stands / drag-out moments, bleeped like the main edit) for "I Heckled Australia's Fastest Men".
Picture comes from the finished edit (captions/receipts baked in); audio is re-mixed from the parts so one music bed
runs under the whole spot: cartoon dialogue from src.mp4, narration from vo/proc, CTA line (accent-gated take Qe8).
Structure: cold-open roast -> setup (2 narration lines) -> 3 rapid heckles with HECKLE #n flashes -> "Same energy next
year!" -> end card + CTA.  Writes promo_16x9.mp4 and promo_9x16.mp4.
usage: python3 promo_build.py"""
import os, re, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import heckle_gfx as g

S = "/tmp/claude-0/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3/scratchpad/cartoon"
FULL = f"{S}/aussie_heckle.mp4"; SRC = f"{S}/in/src.mp4"; AUD = f"{S}/aud"; VO = f"{S}/vo/proc"
WK = f"{S}/promo"; os.makedirs(WK, exist_ok=True)
FPS = 24; SR = 48000

# finished-edit offsets: cartoon src range start -> output start (from build/edl.json)
CART = [(0, 0.0), (4.0, 34.7), (33.375, 106.7), (66.083, 176.8), (110.542, 258.0), (135.542, 329.5), (148.542, 350.8)]
def full_t(src_t):
    a, o = [c for c in CART if c[0] <= src_t][-1]
    return o + src_t - a
P1 = 6.5 + 0.35                       # VO part 1 starts here in the finished edit (segment start + lead)


def wav(path, ss=None, t=None, ch=2):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", path] + \
          (["-t", str(t)] if t is not None else []) + ["-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()


def run(cmd): subprocess.run(cmd, check=True)


# ------------------------------------------------------------- shots
# kind: clip (src dialogue), vo (narration p1), card (HECKLE flash on frozen first frame), end
SHOTS = [   # v2 (user: "use the most provocative, outlandish parts"; loved the stands / dragged-out / "rolled" bits)
    dict(kind="clip", a=167.30, b=174.10),     # Look at y'all. Uncoordinated ass Neanderthals. Rolled as a [bleep]! ...never be [bleep]!
    dict(kind="clip", a=0.00, b=3.50),         # Good morning, Gold Coast. Y'all ready to get embarrassing?
    dict(kind="clip", a=19.75, b=22.80),       # Y'all Australians always run in fraudulent times.
    dict(kind="clip", a=110.80, b=113.45),     # The first two? [bleep], it's 10 hurdles!
    dict(kind="clip", a=152.50, b=155.10),     # Bro! Bro, keep yo ass on the mixed relays!
    dict(kind="clip", a=178.10, b=182.95),     # security: I'm about to peel yo ass up outta here...
    dict(kind="clip", a=184.65, b=191.45),     # dragged out: Uncoordinated Neanderthals! Rolled! Y'all rolled as a [bleep]! Same energy next year!
    dict(kind="end", dur=5.6),
]
CARD = 0.7


def dur(s):
    if s["kind"] in ("clip", "vo"): return round((s["b"] - s["a"]) * FPS) / FPS
    return CARD if s["kind"] == "card" else s["dur"]


def endcard():
    bgp = f"{WK}/end_bg.png"
    im = Image.open(f"{S}/gen/s21.png").convert("RGB").resize((1920, 1080), Image.LANCZOS)
    # darken the right side so the title reads
    sh = Image.new("L", (1920, 1080), 0); d = ImageDraw.Draw(sh)
    for x in range(1920): d.line([(x, 0), (x, 1080)], fill=int(max(0, min(1, (x - 700) / 700)) * 150))
    im = Image.composite(Image.new("RGB", im.size, (10, 6, 20)), im, sh); im.save(bgp)
    ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    cx = 1390
    g.stroke_text(d, (cx, 300), "I HECKLED", g.font(g.BANG, 130), fill=g.YEL, sw=10)
    g.stroke_text(d, (cx, 470), "AUSTRALIA'S", g.font(g.LUCK, 150), sw=14)
    g.stroke_text(d, (cx, 640), "FASTEST MEN", g.font(g.LUCK, 150), sw=14)
    f = g.font(g.BANG, 70); txt = "FULL VIDEO ON MY CHANNEL"; tw = f.getlength(txt) + 80
    d.rounded_rectangle([cx - tw / 2, 780, cx + tw / 2, 890], 18, fill=g.RED, outline=g.INK, width=7)
    d.text((cx, 838), txt, font=f, fill=(255, 255, 255, 255), anchor="mm")
    ov.save(f"{WK}/end_ov.png")
    return bgp, f"{WK}/end_ov.png"


def render_shot(i, s):
    out = f"{WK}/s{i:02d}.mp4"; D = dur(s)
    enc = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
    if s["kind"] in ("clip", "vo"):
        t0 = full_t(s["a"]) if s["kind"] == "clip" else P1 + s["a"]
        # crop=True: zoom past the bottom third so the main edit's censored caption is out of frame
        base = "crop=1536:864:192:0," if s.get("crop") else ""
        ins, flt = ["-ss", f"{t0:.3f}", "-t", f"{D:.3f}", "-i", FULL], f"[0:v]{base}scale=1920:1080,setsar=1[v0]"
        last = "v0"
        for k, (c0, c1, txt) in enumerate(s.get("cap", [])):
            p = f"{WK}/cap{i}_{k}.png"; g.caption(txt, y=990, size=80).save(p)
            ins += ["-i", p]
            flt += f";[{last}][{k + 1}:v]overlay=0:0:enable='between(t,{c0},{c1})'[c{k}]"; last = f"c{k}"
        run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", flt, "-map", f"[{last}]"] + enc + [out])
    elif s["kind"] == "card":
        fz = f"{WK}/fz{i}.png"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{full_t(s['next_a']):.3f}", "-i", FULL, "-frames:v", "1", "-vf", "scale=1920:1080", fz])
        im = ImageEnhance.Brightness(Image.open(fz).convert("RGB").filter(ImageFilter.GaussianBlur(6))).enhance(0.6); im.save(fz)
        ch = f"{S}/build/ov_ch{s['n']}.png"
        # burst punches in from 130% to 100% over 0.15 s
        flt = (f"[1:v]format=rgba,scale=w='1920*max(1,1.3-2*t)':h=-1:eval=frame[o];"
               f"[0:v][o]overlay=(W-w)/2:(H-h)/2:eval=frame,format=yuv420p")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{D}", "-i", fz, "-loop", "1", "-t", f"{D}", "-i", ch,
             "-filter_complex", flt] + enc + [out])
    else:
        bgp, ovp = endcard()
        n = int(D * FPS)
        flt = (f"[0:v]scale=2112:1188,zoompan=z='1+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS}[b];"
               f"[1:v]format=rgba,fade=in:st=0.25:d=0.3:alpha=1[o];[b][o]overlay=0:0,format=yuv420p")
        run(["ffmpeg", "-v", "error", "-y", "-i", bgp, "-loop", "1", "-t", f"{D}", "-i", ovp,
             "-filter_complex", flt, "-frames:v", str(n)] + enc + [out])
    return out


# ------------------------------------------------------------- picture
starts, t = [], 0.0
for s in SHOTS: starts.append(t); t += dur(s)
TOTAL = t
files = [render_shot(i, s) for i, s in enumerate(SHOTS)]
open(f"{WK}/list.txt", "w").write("".join(f"file '{f}'\n" for f in files))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WK}/list.txt", "-c", "copy", f"{WK}/pic.mp4"])

# ------------------------------------------------------------- audio
N = int(TOTAL * SR) + SR; mix = np.zeros((N, 2), np.float32); voice = np.zeros(N, np.float32)
def put(x, t0, gain=1.0, fade=0.03, track_voice=False):
    i = int(t0 * SR); x = x[: N - i].copy(); f = int(fade * SR)
    if f and len(x) > 2 * f:
        r = np.linspace(0, 1, f)[:, None]; x[:f] *= r; x[-f:] *= r[::-1]
    mix[i:i + len(x)] += x * gain
    if track_voice: voice[i:i + len(x)] = np.maximum(voice[i:i + len(x)], 1)

TX = json.load(open(f"{S}/tx.json"))
BLEEP = re.compile(r"nigg|bitch|shit", re.I)          # same words the main edit bleeps
def bleeped(a, D):
    x = wav(SRC, a, D); ws = [w for seg in TX for w in seg["words"]]
    for k, (w0, w1, w) in enumerate(ws):
        if a <= w0 < a + D and BLEEP.search(w):
            nxt = ws[k + 1][0] if k + 1 < len(ws) else w1 + 0.1
            i0, i1 = int((w0 - 0.03 - a) * SR), int((min(nxt, w1 + 0.15) - a) * SR)
            i0, i1 = max(0, i0), min(len(x), i1)
            tt = np.arange(i1 - i0) / SR
            x[i0:i1] = (0.32 * np.sin(2 * np.pi * 1000 * tt))[:, None]
    return x

cta = wav(f"{VO}/cta.wav")
for s, t0 in zip(SHOTS, starts):
    D = dur(s)
    if s["kind"] == "clip": put(bleeped(s["a"], D), t0, 1.0, track_voice=True)
    elif s["kind"] == "vo": put(wav(f"{VO}/p1.wav", s["a"], D), t0, 1.0, track_voice=True)
    elif s["kind"] == "end": put(cta, t0 + 0.55, 1.0, track_voice=True)

# music bed, ducked under any voice/dialogue, up on the end card's tail
mus = wav(f"{AUD}/m1.mp3", 0, TOTAL + 1)[:N]
duck = np.convolve(voice, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
gain = 0.30 - 0.18 * np.clip(duck, 0, 1)
gain[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
mix[:len(mus)] += mus * gain[:len(mus), None]
put(wav(f"{AUD}/stadium.mp3", 0, TOTAL)[:N], 0, 0.10, fade=0.5)

# SFX (sparse): crowd "ooh" after the cold open, record scratch into "Good morning", rim shot after the hurdle line,
# crowd "ooh" as security walks up, boing on the end card
sfx = [("ooh", starts[1] - 0.5, 0.45), ("scratch", starts[1] - 0.12, 0.8), ("rim", starts[4] - 0.1, 0.6),
       ("ooh", starts[5] + 0.2, 0.35), ("boing", starts[-1] + 0.25, 0.8)]
for name, t0, gn in sfx:
    x = wav(f"{AUD}/{name}.mp3"); x = x[: int((3.0 if name != "ooh" else 2.2) * SR)]
    put(x, t0, gn, fade=0.02 if name != "ooh" else 0.3)

mix = mix[:int(TOTAL * SR)]
mix.astype(np.float32).tofile(f"{WK}/mix.f32")
run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"{WK}/mix.f32",
     "-af", "loudnorm=I=-14:TP=-1.0:LRA=9", "-ar", str(SR), f"{WK}/mix.wav"])

# ------------------------------------------------------------- outputs
O16, O9 = f"{S}/promo_16x9.mp4", f"{S}/promo_9x16.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{WK}/pic.mp4", "-i", f"{WK}/mix.wav", "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", O16])
# vertical: blurred darkened fill, 16:9 centred, title on top
top = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
g.stroke_text(d, (540, 330), "I HECKLED", g.font(g.BANG, 120), fill=g.YEL, sw=9)
g.stroke_text(d, (540, 470), "AUSTRALIA'S FASTEST MEN", g.font(g.LUCK, 84), sw=9)
top.save(f"{WK}/v_top.png")
flt = (f"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.25[bg];"
       f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2[c];[c][1:v]overlay=0:0:enable='lt(t,{starts[-1]:.2f})',format=yuv420p")
run(["ffmpeg", "-v", "error", "-y", "-i", O16, "-i", f"{WK}/v_top.png", "-filter_complex", flt, "-map", "0:a",
     "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "copy", O9])
print(f"done {TOTAL:.2f}s", O16, O9)
