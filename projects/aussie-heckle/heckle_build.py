"""Aussie heckle cartoon: post-production build.
The user's cartoon (src.mp4, 193.7 s) stays intact with its own audio; narration parts in the user's clone voice are
inserted at scene cuts, over new cartoon stills (Ken Burns) with "receipt" cards, plus comic captions on the
cartoon dialogue, bleeps on slurs/profanity, punch-ins on roast lines, instant replays, music beds and cartoon SFX.
usage: python3 heckle_build.py [--preview]"""
import json, os, re, subprocess, sys, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heckle_gfx as g

S = "/tmp/claude-0/-home-user/9c604270-316e-5b2c-b8cd-3de373b077b3/scratchpad/cartoon"
SRC = f"{S}/in/src.mp4"; GEN = f"{S}/gen"; REF = f"{S}/ref"; AUD = f"{S}/aud"; VO = f"{S}/vo/proc"
WK = f"{S}/build"; os.makedirs(WK, exist_ok=True)
FPS = 24; SR = 48000
OUT = f"{S}/aussie_heckle.mp4"

TX = json.load(open(f"{S}/tx.json"))                      # cartoon whisper: segments with words [s,e,w]
VW = {int(k): v for k, v in json.load(open(f"{S}/vo/words.json")).items()}   # narration words per part
BLEEP = re.compile(r"nigg|bitch|shit", re.I)


def fr(t): return int(round(t * FPS))


def wav(path):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                                        capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def at(part, word, n=1, after=0.0):
    """start time of the n-th word in a narration part matching `word` (prefix, case-insensitive), after `after`."""
    k = 0
    for s, e, w in VW[part]:
        if s < after: continue
        if re.sub(r"[^a-z0-9.']", "", w.lower()).startswith(word.lower()):
            k += 1
            if k == n: return s
    raise KeyError(f"{part}:{word}")


# ---------------------------------------------------------------- overlays
PNG = {}
def png(name, im):
    p = f"{WK}/ov_{name}.png"
    if name not in PNG: im.save(p); PNG[name] = p
    return p


def captions_for(a, b):
    """caption overlays (src-time) for cartoon range [a,b): chunks of <=6 words, censored, numbers highlighted."""
    out = []
    for seg in TX:
        ws = [w for w in seg["words"] if a <= w[0] < b]
        for i in range(0, len(ws), 6):
            ch = ws[i:i + 6]
            toks = []
            for s, e, w in ch:
                w = w.strip()
                if BLEEP.search(w): w = "#@%!" + ("," if w.endswith(",") else "!" if w.endswith("!") else "")
                elif re.search(r"\d", w): w = f"[{w}]"
                toks.append(w)
            txt = " ".join(toks)
            t0 = ch[0][0]; t1 = min(ch[-1][1] + 0.35, ws[i + 6][0] if i + 6 < len(ws) else ch[-1][1] + 0.35)
            out.append((png("cap_%d" % int(t0 * 100), g.caption(txt)), t0, t1, "none"))
    return out


# ---------------------------------------------------------------- segments
SEG = []          # dicts: kind, dur, ...  (built in order; output times computed after)


def cartoon(a, b, punch=(), extra=()):
    SEG.append(dict(kind="cartoon", a=a, b=b, dur=(fr(b) - fr(a)) / FPS, punch=punch,
                    ov=captions_for(a, b) + [(p, t0, t1, an) for p, t0, t1, an in extra]))


def replay(a, b, speed=0.6):
    SEG.append(dict(kind="replay", a=a, b=b, speed=speed, dur=fr((b - a) / speed) / FPS,
                    ov=[(png("tag_replay", g.tag("INSTANT REPLAY")), 0, 99, "drop")]))


def still_seq(part, shots, lead=0.35, tail=0.5, trim=0.0, music="m1"):
    """shots: list of (start_word_time, image, zoom_dir, overlays[(png, t0_vo, t1_vo, anim)]); times in VO-part seconds."""
    vlen = len(wav(f"{VO}/p{part}.wav")) / SR - trim
    total = fr(lead + vlen + tail) / FPS
    subs = []
    for i, (t, img, zd, ov) in enumerate(shots):
        s0 = 0 if i == 0 else lead + t - trim
        s1 = total if i == len(shots) - 1 else lead + shots[i + 1][0] - trim
        subs.append(dict(img=img, zd=zd, d0=s0, d1=s1,
                         ov=[(p, lead + t0 - trim - s0, (lead + t1 - trim - s0) if t1 < 900 else 99, an) for p, t0, t1, an in ov]))
    SEG.append(dict(kind="vo", part=part, lead=lead, trim=trim, dur=total, subs=subs, music=music))


def bg(name, dark=1.0, blur=0):
    p = f"{WK}/bg_{name}.png"
    if not os.path.exists(p):
        src = f"{GEN}/{name}.png" if os.path.exists(f"{GEN}/{name}.png") else f"{REF}/{name}.jpg"
        im = Image.open(src).convert("RGB").resize((1920, 1080), Image.LANCZOS)
        if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
        if dark != 1.0: im = ImageEnhance.Brightness(im).enhance(dark)
        im.save(p)
    return p


R = lambda name, *a, **k: png(name, g.receipt(*a, **k))
NEVER = 999

# ---- cold open + title
cartoon(0.0, 4.0)
frz = f"{WK}/bg_freeze.png"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3.95", "-i", SRC, "-frames:v", "1", "-vf", "scale=1920:1080", frz], check=True)
SEG.append(dict(kind="title", img=frz, dur=2.5, ov=[(png("title", g.title("I PULLED UP TO AUSTRALIA", "TO HECKLE", "WIND-AIDED TIMES ONLY")), 0.0, 99, "drop")]))

# ---- P1: intro
still_seq(1, [
    (0, bg("s01"), "in", [(R("gout", "PERTH NATIONALS 2025", [("GOUT GOUT 100m", "9.99"), ("WIND", "+3.5"), "-", ("GOUT GOUT 100m", "9.99"), ("WIND", "+2.6")], total=("LEGAL LIMIT", "+2.0"), stamp_txt="THROWN OUT"), at(1, "gout"), NEVER, "drop")]),
    (at(1, "packed"), bg("s02"), "out", []),
    (at(1, "first", 1, after=20), bg("r9", 0.55, 3), "in", [(png("ch1", g.chapter(1, "LACHLAN KENNEDY", "WORLD-CLASS FOR 60 METERS")), at(1, "first", 1, after=20), NEVER, "drop")]),
], music="m1")

# ---- cartoon: Kennedy roast, part 1
cartoon(4.0, 33.375, punch=[(16.1, 19.3), (25.8, 30.3)])

# ---- P2: Kennedy backstory
still_seq(2, [
    (0, bg("s03"), "in", []),
    (at(2, "before"), bg("s04"), "left", []),
    (at(2, "first"), bg("s05"), "in", []),
    (at(2, "now"), bg("s06"), "out", [
        (R("indoors", "WORLD INDOORS 2025", [("60m", "6.50"), ("MEDAL", "SILVER")], stamp_txt="LEGIT", stamp_col=g.GRN), at(2, "silver"), at(2, "this"), "drop"),
        (R("cwg", "COMMONWEALTH GAMES 2026", [("100m", "9.85"), ("WIND", "+1.3"), ("MEDAL", "SILVER")], stamp_txt="REAL", stamp_col=g.GRN), at(2, "this"), NEVER, "drop")]),
    (at(2, "listen") - 0.25, bg("s07"), "in", [
        (R("adelaide", "ADELAIDE  FEB 2025", [("100m", "10.10"), ("WIND", "+5.3"), "-", ("LEGAL LIMIT", "+2.0")], total=("COUNTS?", "NO"), stamp_txt="WIND-AIDED"), at(2, "where"), NEVER, "drop")]),
    (at(2, "said", 2) - 0.3, bg("s08"), "right", [
        (png("q_first60", g.bubble("The first 60 definitely feels better than the last 40.", "Lachlan Kennedy, Adelaide 2025")), at(2, "the", 1, after=at(2, "quote")), NEVER, "drop")]),
], music="m1")

# ---- cartoon: form + "first 60 / no top-end" roast (echoes his own quote)
cartoon(33.375, 66.083, punch=[(38.9, 40.6), (44.4, 48.2), (48.6, 54.2), (60.0, 64.2)])

# ---- P3: Kennedy receipts
still_seq(3, [
    (0, bg("s09"), "in", [(R("nairobi", "FIRST SUB-10", [("100m", "9.98"), ("WHERE", "NAIROBI"), ("THE AIR", "THIN")], stamp_txt="ALTITUDE"), at(3, "nairobi"), NEVER, "drop")]),
    (at(3, "tokyo"), bg("s10"), "out", [(png("st_tokyo", g.place(g.stamp("MISSED WORLDS", size=110), (1380, 300), shadow=False)), at(3, "back"), NEVER, "drop")]),
    (at(3, "then"), bg("s11"), "in", [(R("n200", "NATIONALS 2026", [("200m FINAL", "WITHDREW"), ("NEXT TO", "GOUT GOUT")], stamp_txt="DUCKED"), at(3, "pulled"), NEVER, "drop")]),
    (at(3, "in", 1, after=at(3, "gout") + 0.3), bg("s12"), "in", [(R("wa", "GLASGOW 100m FINAL", [("KENNEDY", "9.85"), ("WORLD ATHLETICS:", ""), ("\"OVERPOWERED IN THE", ""), (" CLOSING STAGES\"", "")]), at(3, "world"), NEVER, "drop")]),
    (at(3, "in", 1, after=at(3, "stages")), bg("s08", 0.9), "left", [(R("g200", "GLASGOW 200m", [("ROUNDS", "20.12w"), ("FINAL", "20.41")], total=("PLACE", "6th"), stamp_txt="WIND-AIDED"), at(3, "ran"), NEVER, "drop")]),
    (at(3, "and", 1, after=at(3, "final", 2)), bg("s13"), "in", [(R("budapest", "BUDAPEST SEP 2026", [("100m SEMI", "10.05"), ("MISSED FINAL BY", "0.02")], stamp_txt="LEFT IN BLOCKS"), at(3, "missed"), NEVER, "drop")]),
    (at(3, "so"), bg("r15"), "in", []),
], music="m2")

# ---- cartoon: form, top end, coach + security
cartoon(66.083, 110.542, punch=[(79.6, 82.8), (97.3, 99.5)])

# ---- P4: Joel Templin (first sentence "Then I seen the hurdles." trimmed; the cartoon just said it)
tj = at(4, "joel") - 0.12
still_seq(4, [
    (tj, bg("r108", 0.55, 3), "in", [(png("ch2", g.chapter(2, "JOEL TEMPLIN", "110m HURDLES")), tj, NEVER, "drop")]),
    (at(4, "joel", 2), bg("s14"), "in", [(R("joel_multi", "JOEL TEMPLIN, 21", [("FROM", "QUEENSLAND"), ("LONG JUMP", "7.43m"), ("DECATHLON", "YES")]), at(4, "long"), NEVER, "drop")]),
    (at(4, "decathlon") + 0.05, bg("s15"), "out", []),
    (at(4, "but"), bg("s16"), "in", [
        (R("joel_pb", "110m HURDLES", [("PERSONAL BEST", "14.04"), ("THE 13.97", "+WIND")], total=("COUNTS?", "NO"), stamp_txt="WIND-AIDED"), at(4, "best"), at(4, "at", 1, after=at(4, "count")), "drop"),
        (R("joel_nats", "NATIONALS 2026", [("JOEL", "8th"), ("WINNER", "13.52"), "-", ("JOEL'S PB", "14.04")], total=("GAP", "0.52"), stamp_txt="8th PLACE"), at(4, "at", 1, after=at(4, "count")), NEVER, "drop")]),
    (at(4, "so", 1, after=at(4, "half")), bg("r108"), "in", [(png("andthen", g.caption("OKAY... [AND] [THEN] [WHAT?]", y=540, size=120)), at(4, "okay"), NEVER, "drop")]),
], trim=tj, music="m2")

# ---- cartoon: hurdles roast + instant replay
cartoon(110.542, 135.542, punch=[(110.9, 113.5), (128.8, 131.4)])
replay(121.542, 126.542)

# ---- P5: Connor Bond
still_seq(5, [
    (0, bg("r141", 0.55, 3), "in", [(png("ch3", g.chapter(3, "CONNOR BOND", "MIXED RELAY SPECIALIST")), 0.3, NEVER, "drop")]),
    (at(5, "conor", 2), bg("s17"), "in", [(R("bond_pb", "CONNOR BOND, 23", [("100m PB", "10.18"), ("WIND", "+1.9"), "-", ("LEGAL LIMIT", "+2.0")], total=("MARGIN", "0.1 m/s"), stamp_txt="CLOSE CALL"), at(5, "best"), NEVER, "drop")]),
    (at(5, "at"), bg("s18"), "out", [(R("bond_nats", "NORMAL WIND", [("NATIONALS 2026", "10.33"), ("PLACE", "4th"), "-", ("WORLD UNI GAMES", "7th")]), at(5, "at"), NEVER, "drop")]),
    (at(5, "where"), bg("s19"), "in", [(R("bond_relay", "WHERE HE SHINES", [("WORLD RELAYS", "MIXED 4x1"), ("TOKYO 4x1 HEAT", "LEADOFF")]), at(5, "relays"), NEVER, "drop")]),
    (at(5, "and", 1, after=at(5, "tokyo")), bg("s20"), "in", []),
    (at(5, "so", 1, after=at(5, "australia")), bg("r141"), "out", []),
], music="m2")

# ---- cartoon: Bond race, replay of the "???" moment, then the rest
cartoon(135.542, 148.542)
replay(143.542, 148.542)
cartoon(148.542, 193.673, punch=[(149.4, 155.5), (170.4, 173.9), (187.7, 191.3)])

# ---- P6: outro
still_seq(6, [
    (0, bg("s21"), "in", [(png("endq", g.caption("WHO I GOTTA [HECKLE] NEXT? COMMENTS BELOW", y=170, size=96)), at(6, "drop"), NEVER, "drop")]),
], tail=2.5, music="m3")


# ---------------------------------------------------------------- render video
def ov_chain(inputs_offset, ov, base="[v]"):
    fl, cur = [], base
    for j, (p, t0, t1, an) in enumerate(ov):
        i = inputs_offset + j
        y = f"'if(lt(t,{t0:.3f}+0.16),-60+60*(t-{t0:.3f})/0.16,0)'" if an == "drop" else "0"
        nxt = f"[o{j}]"
        fl.append(f"{cur}[{i}:v]overlay=x=0:y={y}:enable='between(t,{t0:.3f},{t1:.3f})'{nxt}")
        cur = nxt
    return fl, cur


ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS)]


def render(i, s):
    out = f"{WK}/seg_{s['kind']}_{s.get('a', 0)}.mp4"
    if os.path.exists(out) and "--reuse" in sys.argv: return out
    nfr = fr(s["dur"])
    if s["kind"] in ("cartoon", "replay"):
        if s["kind"] == "cartoon":
            ins = ["-ss", f"{s['a']:.3f}", "-t", f"{s['dur'] + 0.2:.3f}", "-i", SRC]
            z = "+".join(f"0.16*between(it,{p0 - s['a']:.3f},{p1 - s['a']:.3f})" for p0, p1 in s["punch"]) or "0"
            base = f"[0:v]scale=1920:1080,zoompan=z='1+{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS}[v]"
            ov = [(p, t0 - s["a"], t1 - s["a"], an) for p, t0, t1, an in s["ov"]]
        else:
            ins = ["-ss", f"{s['a']:.3f}", "-t", f"{s['b'] - s['a']:.3f}", "-i", SRC]
            base = f"[0:v]setpts=PTS/{s['speed']},fps={FPS},scale=1920:1080,eq=saturation=0.75[v]"
            ov = s["ov"]
    else:   # title: zoom on a frozen frame
        ins = ["-loop", "1", "-t", f"{s['dur']:.3f}", "-i", s["img"]]
        base = f"[0:v]scale=3840:-2,zoompan=z='1+0.10*on/{nfr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS}[v]"
        ov = s["ov"]
    for p, *_ in ov: ins += ["-loop", "1", "-i", p]
    fl, cur = ov_chain(1, ov)
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join([base] + fl), "-map", cur,
                    "-frames:v", str(nfr)] + ENC + [out], check=True)
    return out


def render_sub(i, j, sub):
    out = f"{WK}/seg_vo{i}_{j}.mp4"; nfr = fr(sub["d1"]) - fr(sub["d0"])
    if os.path.exists(out) and "--reuse" in sys.argv: return out
    zd = sub["zd"]
    z = {"in": f"1+0.10*on/{nfr}", "out": f"1.10-0.10*on/{nfr}"}.get(zd, "1.08")
    x = {"left": f"(iw-iw/zoom)*(1-on/{nfr})", "right": f"(iw-iw/zoom)*on/{nfr}"}.get(zd, "iw/2-(iw/zoom/2)")
    ins = ["-loop", "1", "-t", f"{nfr / FPS + 0.1:.3f}", "-i", sub["img"]]
    base = f"[0:v]scale=3840:-2,zoompan=z='{z}':x='{x}':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS}[v]"
    for p, *_ in sub["ov"]: ins += ["-loop", "1", "-i", p]
    fl, cur = ov_chain(1, sub["ov"])
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join([base] + fl), "-map", cur,
                    "-frames:v", str(nfr)] + ENC + [out], check=True)
    return out


# ---------------------------------------------------------------- audio
def loop_to(x, n):
    reps = int(np.ceil(n / len(x))) + 1
    return np.tile(x, (reps, 1))[:n]


def fade(x, fi, fo):
    n = len(x); a = np.ones(n, np.float32)
    k = min(int(fi * SR), n); a[:k] = np.linspace(0, 1, k)
    k = min(int(fo * SR), n); a[n - k:] = np.minimum(a[n - k:], np.linspace(1, 0, k))
    return x * a[:, None]


def build_audio(starts, total):
    mix = np.zeros((int(total * SR) + SR, 2), np.float32)
    def add(x, t, gain=1.0):
        i = int(t * SR); n = min(len(x), len(mix) - i)
        if n > 0: mix[i:i + n] += x[:n] * gain
    cart = wav(f"{WK}/cartoon_norm.wav")
    # bleeps on the cartoon track
    for seg in TX:
        for s, e, w in seg["words"]:
            if BLEEP.search(w):
                i0, i1 = int((s - 0.06) * SR), int((e + 0.10) * SR)
                t = np.arange(i1 - i0) / SR
                cart[i0:i1] = (0.22 * np.sin(2 * np.pi * 1000 * t))[:, None]
    sfx = {k: wav(f"{AUD}/{k}.mp3") for k in ["scratch", "ooh", "wind", "slide", "rim", "pop", "boing", "stadium"]}
    mus = {k: wav(f"{AUD}/{k}.mp3") for k in ["m1", "m2", "m3"]}
    hits = []   # (time, sfx, gain)
    for s, t0 in zip(SEG, starts):
        if s["kind"] == "cartoon":
            a = int(s["a"] * SR); x = fade(cart[a:a + int(s["dur"] * SR)], 0.02, 0.04); add(x, t0)
            for tt, k, gn in [(40.7, "ooh", 0.35), (54.3, "rim", 0.6), (113.6, "ooh", 0.35), (174.0, "ooh", 0.3), (99.6, "boing", 0.5)]:
                if s["a"] <= tt < s["b"]: hits.append((t0 + tt - s["a"], k, gn))
        elif s["kind"] == "replay":
            add(fade(loop_to(sfx["stadium"], int(s["dur"] * SR)), 0.2, 0.3), t0, 0.5)
            hits.append((t0 + 0.05, "slide", 0.55))
            hits.append((t0 + s["dur"] - 1.6, "ooh", 0.3))
        elif s["kind"] == "title":
            add(fade(cart[int(3.95 * SR):int(3.95 * SR) + int(0.15 * SR)], 0, 0.1), t0)
            hits.append((t0, "scratch", 0.8))
        else:
            v = wav(f"{VO}/p{s['part']}.wav")[int(s["trim"] * SR):]
            add(fade(v, 0.01, 0.05), t0 + s["lead"], 1.0)
            n = int(s["dur"] * SR)
            m = mus[s["music"]]
            m = fade(loop_to(m, n) if s["music"] != "m3" else np.vstack([m, np.zeros((max(0, n - len(m)), 2), np.float32)])[:n], 0.4, 0.8)
            add(m, t0, 0.14)
            add(fade(loop_to(sfx["stadium"], n), 0.5, 0.5), t0, 0.12)
            for sub in s["subs"]:
                for p, ot, *_ in sub["ov"]:
                    hits.append((t0 + sub["d0"] + ot, "pop", 0.45))
    if True:   # wind gust on the two hurricane shots
        p1 = starts[[k for k, s in enumerate(SEG) if s.get("part") == 1][0]]
        hits.append((p1 + 0.1, "wind", 0.5))
        k2 = [k for k, s in enumerate(SEG) if s.get("part") == 2][0]
        hits.append((starts[k2] + SEG[k2]["subs"][4]["d0"], "wind", 0.45))
        k4 = [k for k, s in enumerate(SEG) if s.get("part") == 4][0]
        hits.append((starts[k4] + SEG[k4]["subs"][1]["d0"] + 0.4, "boing", 0.45))
    hits.sort(); last = -9
    for t, k, gn in hits:            # min 0.9 s between hits so pops never stack
        if t - last < 0.9: continue
        add(sfx[k], t, gn); last = t
    pk = np.abs(mix).max()
    if pk > 0.98: mix *= 0.98 / pk
    return mix[:int(total * SR)]


if __name__ == "__main__":
    preview = "--preview" in sys.argv
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-vn", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", str(SR), "-ac", "2",
                    f"{WK}/cartoon_norm.wav"], check=True)
    starts, t = [], 0.0
    for s in SEG: starts.append(t); t += fr(s["dur"]) / FPS
    total = t
    print(f"{len(SEG)} segments, total {total:.1f}s ({total / 60:.2f} min)")
    json.dump([dict(kind=s["kind"], start=round(st, 2), dur=round(s["dur"], 2), part=s.get("part"), a=s.get("a"))
               for s, st in zip(SEG, starts)], open(f"{WK}/edl.json", "w"), indent=1)
    files = []
    for i, s in enumerate(SEG):
        if s["kind"] == "vo":
            for j, sub in enumerate(s["subs"]): files.append(render_sub(s["part"], j, sub))
        else: files.append(render(i, s))
        print("rendered", i, s["kind"], flush=True)
    with open(f"{WK}/list.txt", "w") as f:
        for p in files: f.write(f"file '{p}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WK}/list.txt", "-c", "copy", f"{WK}/video.mp4"], check=True)
    mix = build_audio(starts, total)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.0",
                    "-ar", str(SR), f"{WK}/mix.wav"], input=mix.tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WK}/video.mp4", "-i", f"{WK}/mix.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                    "-shortest", "-movflags", "+faststart", OUT], check=True)
    print("done", OUT)
