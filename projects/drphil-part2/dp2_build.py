"""Dr. Phil part 2 (Austin Wallace double standard): vertical 1080x1920 build, same "receipt" identity as part 1.
python3 dp2_build.py plan|clips|base|trans|over|audio|mux|all  [stills T ...]"""
import sys, os, json, subprocess, math, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "/home/user/YouTube-/tools")
sys.path.insert(0, "/home/user/YouTube-/projects/drphil-5-years")
import dpgfx as G

P = os.path.dirname(os.path.abspath(__file__)); P1 = "/home/user/YouTube-/projects/drphil-5-years"
SC = "/tmp/claude-0/s/851109951036/scratchpad/drphil"; TT = SC + "/tt"
OUT = "/tmp/claude-0/s/851109951036/scratchpad/dp2/build"; os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
SRC = {"S": SC + "/src_video.mov", "L": TT + "/lookme.mp4", "GA": TT + "/goagainst.mp4", "OS": TT + "/orig_spikes.mp4",
       "GF": TT + "/godforbid.mp4", "ST": TT + "/story1.mp4", "K": TT + "/kicked.mp4"}
WORDS = {"GF": TT + "/godforbid.json", "ST": TT + "/story1.json", "K": TT + "/kicked.json"}
LSTRIP = (0, 350, 576, 324)
def sfull(cx=960): return (int(cx - 304), 0, 608, 1080)
GA_FULL = (0, 190, 720, 690); GA_SPLIT = (0, 0, 720, 620); OS_TOP = (0, 0, 720, 600)
VF = (0, 0, 576, 1024)      # story1 / godforbid: already 9:16
KF = (0, 0, 720, 1280)      # kicked: 9:16
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

def V(src, a, d, lay, rect, grade="tv"): return dict(src=src, a=a, d=d, lay=lay, rect=rect, grade=grade)
def bite(parts, spk, **kw):
    """parts: [(src, a, b)], whole sentences; visuals = each part full-frame"""
    vis = [V(s, a, b - a, "full", KF if s == "K" else VF, "now" if s in ("K", "GF") else "tv") for s, a, b in parts]
    return dict(kind="bite", parts=parts, vis=vis, spk=spk, **kw)
BLOCKS = [
 bite([("ST", 361.04, 374.60)], "DR. PHIL · 2021"),
 dict(kind="vo", vo="1", vis=[V("S", 0.0, 2.4, "full", sfull(830)), V("GF", 470.0, 2.8, "full", VF), V("S", 8.0, 2.4, "full", sfull(980)),
      V("L", 27.0, 2.6, "panel", LSTRIP), V("GF", 468.5, None, "full", VF)]),
 dict(kind="vo", vo="2", vis=[V("K", 24.0, 3.0, "full", KF, "now"), V("S", 2.1, 3.0, "full", sfull(900)), V("ST", 1.0, None, "full", VF)]),
 bite([("ST", 61.80, 102.98)], "ME · TIKTOK"),
 dict(kind="vo", vo="3", vis=[V("K", 4.0, 3.0, "full", KF, "now"), V("K", 48.0, 3.4, "full", KF, "now"), V("K", 84.5, None, "full", KF, "now")]),
 bite([("K", 38.36, 53.45), ("K", 63.14, 73.98), ("K", 77.96, 89.45)], "ME · TIKTOK", nocap=True),
 dict(kind="vo", vo="4", vis=[V("S", 17.0, 3.0, "full", sfull(1000)), V("L", 44.0, None, "panel", LSTRIP)]),
 bite([("ST", 102.93, 116.55)], "ME · TIKTOK"),
 dict(kind="vo", vo="5", vis=[V("S", 21.0, None, "full", sfull(980))]),
 bite([("ST", 135.58, 166.45)], "ME · TIKTOK"),
 dict(kind="vo", vo="6", vis=[V("ST", 236.0, 4.0, "full", VF), V("S", 24.2, 4.5, "panel", (0, 0, 1920, 1080)), V("L", 97.0, None, "panel", LSTRIP)]),
 bite([("ST", 265.95, 275.92), ("ST", 311.93, 318.45)], "ME  /  DR. PHIL"),
 dict(kind="vo", vo="7", vis=[V("S", 50.0, None, "full", sfull(960), "bw")]),
 bite([("ST", 334.42, 354.85)], "DR. PHIL · 2021"),
 dict(kind="vo", vo="8", vis=[V("GF", 470.0, 4.0, "full", VF, "now"), V("GF", 205.0, 4.0, "full", VF, "now"), V("GF", 232.0, None, "full", VF, "now")]),
 bite([("GF", 260.04, 269.45)], "AUSTIN · DR. PHIL SHOW"),
 dict(kind="vo", vo="9", vis=[V("GF", 245.0, 3.0, "full", VF, "now"), V("GF", 264.0, 3.0, "full", VF, "now"), V("GF", 288.0, 3.0, "full", VF, "now"), V("GF", 340.0, None, "full", VF, "now")]),
 bite([("GF", 271.84, 284.00), ("GF", 402.60, 410.50)], "AUSTIN  /  LOGAN PAUL"),
 dict(kind="vo", vo="10", vis=[V("GF", 456.0, 3.5, "full", VF), V("GF", 480.0, None, "full", VF)]),
 bite([("GF", 460.35, 467.95), ("GF", 491.62, 510.30)], "DR. PHIL  /  AUSTIN"),
 dict(kind="vo", vo="11", vis=[V("GF", 350.0, 4.0, "full", VF, "now"), V("GF", 380.0, 4.0, "full", VF, "now"), V("GF", 300.0, None, "full", VF, "now")]),
 bite([("GF", 530.22, 546.10)], "ME · TIKTOK"),
 dict(kind="vo", vo="12", vis=[V("GF", 214.0, 4.0, "full", VF, "now"), V("GF", 296.0, 4.0, "full", VF, "now"), V("GF", 425.0, 4.0, "full", VF, "now"), V("S", 62.0, None, "full", sfull(960), "bw")]),
 dict(kind="vo", vo="13a", vis=[V("GA", 46.5, 4.0, "panel", GA_FULL, "now"), V("OS", 24.0, None, "panel", OS_TOP, "now")]),
 dict(kind="vo", vo="13b", vis=[V("GA", 4.5, 3.0, "panel", GA_SPLIT, "now"), V("OS", 36.0, 3.0, "panel", OS_TOP, "now"), V("color", 0, None, "color", None, "none")]),
 dict(kind="vo", vo="14", vis=[V("S", 45.0, 3.0, "full", sfull(960), "bw"), V("GF", 470.0, 3.0, "full", VF, "bw"), V("S", 61.0, 3.0, "full", sfull(960), "bw"),
      V("GF", 492.0, 3.0, "full", VF, "bw"), V("GA", 52.0, None, "panel", GA_FULL, "now")]),
 dict(kind="vo", vo="15", vis=[V("GA", 53.0, 4.0, "panel", GA_FULL, "now"), V("S", 0.0, None, "full", sfull(830))], pad=1.2),
]

def timeline():
    t = 0.0; out = []
    for B in BLOCKS:
        B = dict(B)
        if B["kind"] == "vo":
            f = f"{P}/vo/{B['vo']}.mp3"; d = dur(f); B["audio"] = (f, 0.0, d)
            B["words"] = G.load_words(f"{P}/vo/{B['vo']}.json", t0=t); pad = B.get("pad", 0.25)
        else:
            d = sum(b - a for _, a, b in B["parts"]); ws, tt = [], t
            for s, a, b in B["parts"]:
                ws += G.load_words(WORDS[s], t0=tt, a=a, b=b); tt += b - a
            B["words"] = ws; pad = B.get("pad", 0.3)
        B["t0"], B["t1"], B["pad"] = t, t + d, pad
        vt = t; total = d + pad; vis = []
        for i, v in enumerate(B["vis"]):
            v = dict(v); vd = v["d"] if v["d"] is not None else (t + total - vt)
            if i == len(B["vis"]) - 1: vd = t + total - vt
            v["t0"], v["dd"] = vt, vd; vt += vd; vis.append(v)
        B["vis"] = vis; out.append(B); t += total
    return out, t
# ---------------------------------------------------------------- clips
GRADE = {"tv": "eq=contrast=1.07:saturation=0.86:gamma=0.97,colorbalance=bs=0.04:bm=0.02:rh=-0.02",
         "bw": "hue=s=0,eq=contrast=1.18:gamma=0.92",
         "now": "eq=contrast=1.05:saturation=1.04,colorbalance=rm=0.03:bm=-0.02",
         "none": "null"}

def clip_cmd(v, i, out):
    d = v["dd"] + 0.05
    if v["lay"] == "color":
        return ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x0c0c0b:s={W}x{H}:r={FPS}:d={d:.3f}", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out]
    x, y, w, h = v["rect"]; g = GRADE[v["grade"]]
    drift = 0.07; dirn = (-1) ** i; Dd = max(d, 0.5)
    if v["lay"] == "full":
        sw, sh = int(W * (1 + drift)) // 2 * 2, int(H * (1 + drift)) // 2 * 2
        xe = f"({sw - W})*(0.5+{0.5 * dirn}*(t/{Dd:.3f}-0.5))"
        fc = f"[0:v]crop={w}:{h}:{x}:{y},scale={sw}:{sh}:flags=lanczos,crop={W}:{H}:'{xe}':'({sh - H})/2',{g},unsharp=5:5:0.4,fps={FPS},setsar=1[v]"
    else:
        fh = int(round(W * h / w / 2) * 2); fw = int(W * 1.04) // 2 * 2; fhh = int(fh * 1.04) // 2 * 2
        xe = f"({fw - W})*(0.5+{0.5 * dirn}*(t/{Dd:.3f}-0.5))"
        fc = (f"[0:v]crop={w}:{h}:{x}:{y},split[a][b];"
              f"[a]scale=-2:{H},crop={W}:{H},boxblur=28:3,eq=brightness=-0.16:saturation=0.7[bg];"
              f"[b]scale={fw}:{fhh}:flags=lanczos,crop={W}:{fh}:'{xe}':'({fhh - fh})/2',{g},unsharp=5:5:0.5[fg];"
              f"[bg][fg]overlay=0:{(H - fh) // 2},fps={FPS},setsar=1[v]")
    return ["ffmpeg", "-v", "error", "-y", "-ss", f"{v['a']:.3f}", "-t", f"{d:.3f}", "-i", SRC[v["src"]], "-filter_complex", fc,
            "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out]

def build_clips(tl, only=None):
    from concurrent.futures import ThreadPoolExecutor
    jobs = []; n = 0
    for B in tl:
        for v in B["vis"]:
            out = f"{OUT}/c{n:03d}.mp4"; v["file"] = out
            if only is None or n in only: jobs.append(clip_cmd(v, n, out))
            n += 1
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(lambda c: subprocess.run(c, capture_output=True, text=True), jobs):
            if r.returncode: print(r.stderr[-800:])
    return n

def build_base(tl):
    """frame-exact concat: trim every clip to its slot length"""
    lst = []; n = 0; fr_total = 0; t_acc = 0.0
    for B in tl:
        for v in B["vis"]:
            t_acc += v["dd"]; fr = int(round(t_acc * FPS)) - fr_total; fr_total += fr
            o = f"{OUT}/t{n:03d}.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/c{n:03d}.mp4", "-vf", f"tpad=stop_mode=clone:stop=30,trim=end_frame={fr},setpts=PTS-STARTPTS",
                            "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", o], check=True)
            lst.append(f"file '{o}'"); n += 1
    open(f"{OUT}/list.txt", "w").write("\n".join(lst))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", f"{OUT}/base.mp4"], check=True)

KINDS = ["blur", "zoom", "rgb", "bloom", "vpush", "leak", "luma", "whip", "push", "dip"]
def cut_list(tl):
    """smooth transitions into and out of every soundbite and at the Austin turn; never the same kind twice in a row"""
    cuts = []; ki = 0
    for i, B in enumerate(tl[1:], 1):
        prev = tl[i - 1]
        if B["kind"] == "bite" or prev["kind"] == "bite" or B.get("vo") in ("8", "13a", "14"):
            k = KINDS[ki % len(KINDS)]; ki += 1
            if B.get("vo") == "8": k = "dip"
            if i == 1: k = "rgb"
            cuts.append((B["vis"][0]["t0"], k))
    for j in range(1, len(cuts)):
        if cuts[j][1] == cuts[j - 1][1]: cuts[j] = (cuts[j][0], KINDS[(KINDS.index(cuts[j][1]) + 3) % len(KINDS)])
    return cuts

# ---------------------------------------------------------------- overlays
def gfx_spec(tl):
    S = []; vo = {B.get("vo"): B for B in tl if B["kind"] == "vo"}
    b = vo["1"]
    S.append((b["t0"] + 0.2, 4.6, lambda t, d: G.headline(t, d, "PART 2 · DR. PHIL SHOW", ["The rest of", "the story."], y=1000, size=150)))
    S.append((b["t0"] + 0.2, b["t1"] - b["t0"], lambda t, d: G.stamp(t, d, "PART 2", "2021")))
    b = vo["2"]; S.append((b["t0"] + 0.3, b["t1"] - b["t0"], lambda t, d: G.stamp(t, d, "HOW I GOT ON THE SHOW", "AGE 19")))
    b = vo["3"]; S.append((b["t0"] + 0.3, b["t1"] - b["t0"], lambda t, d: G.headline(t, d, "WEDNESDAY: THE CALL", ["Friday:", "practice."], y=330, size=140, kcol=G.RED)))
    b = vo["5"]; S.append((b["t0"] + 0.1, b["t1"] - b["t0"] + 0.1, lambda t, d: G.quote(t, d, "We can help you grow.", "WHAT THEY TOLD ME ON THE PHONE", y=560, mark=G.GREEN)))
    b = vo["6"]; S.append((b["t0"] + 0.3, b["t1"] - b["t0"], lambda t, d: G.headline(t, d, "FULL-TIME STUDENT-ATHLETE", ["Full ride.", "No time for a job."], y=300, size=120)))
    b = vo["7"]; S.append((b["t0"] + 0.1, b["t1"] - b["t0"] + 0.1, lambda t, d: G.quote(t, d, "You should not give him one thin dime.", "DR. PHIL, 2021", y=560)))
    b = vo["8"]; S.append((b["t0"] + 0.2, 5.0, lambda t, d: G.headline(t, d, "ONE WEEK LATER", ["Austin", "Wallace."], y=300, size=160, kcol=G.RED)))
    b = vo["8"]; S.append((b["t0"] + 5.4, b["t1"] - b["t0"] - 5.2, lambda t, d: G.stamp(t, d, "WELDER · $100K+ A YEAR", "AGE 22")))
    b = vo["9"]; S.append((b["t0"] + 0.2, b["t1"] - b["t0"], lambda t, d: G.stamp(t, d, "QUIT WITH NO NOTICE", "12 HOURS TO A FIGHT")))
    b = vo["11"]; S.append((b["t0"] + 0.2, 6.0, lambda t, d: G.headline(t, d, "WHAT THEY GAVE HIM", ["Creators with", "millions."], y=300, size=130, kcol=G.RED)))
    b = vo["11"]; S.append((b["t1"] - 5.4, 5.6, lambda t, d: G.quote(t, d, "The same dream he told my parents not to fund.", "ONE WEEK APART", y=520, size=92)))
    b = vo["12"]; S.append((b["t0"] + 0.2, 6.5, lambda t, d: G.headline(t, d, "AUSTIN TODAY", ["~1M followers.", "Back at work."], y=300, size=120, kcol=G.RED)))
    b = vo["13b"]; S.append((b["t1"] - 6.6, 6.8, lambda t, d: G.headline(t, d, "NOVEMBER 2026 · ONE MONTH", ["$21,000+", "on my own."], y=760, size=170)))
    b = vo["14"]; S.append((b["t0"] + 2.6, 5.6, lambda t, d: G.quote(t, d, "Ten times harder for half the credit.", "SOME OF US", y=520, size=100, mark=G.GREEN)))
    b = vo["14"]; S.append((b["t1"] - 5.2, 5.4, lambda t, d: G.headline(t, d, "SAME STAGE · ONE WEEK APART", ["A hand up.", "A lecture."], y=330, size=140, kcol=G.RED)))
    b = vo["15"]; S.append((b["t1"] - 3.4, 4.6, lambda t, d: G.headline(t, d, "PART 3?", ["Let ’em", "watch."], y=420, size=170)))
    return S

def cap_spec(tl):
    C = []
    for B in tl:
        if not B["words"] or B.get("nocap"): continue
        spk = B.get("spk") if B["kind"] == "bite" else None
        face = any(v["src"] in ("ST", "GF") for v in B["vis"])   # my TikToks: face cam sits at the bottom
        C.append((B, G.chunks(B["words"], 24), spk, 1250 if face else 1470, 74))
    return C
def overlay(tl, src, out, stills=None):
    spec = gfx_spec(tl); caps = cap_spec(tl); bot = G.grad_bottom(1.0, 0.6, 200); band = G.scrim(1.0, 0.585, 0.70, 150)
    total = tl[-1]["t0"] + (tl[-1]["t1"] - tl[-1]["t0"]) + tl[-1]["pad"]
    from PIL import Image
    if stills:
        dec = None
    else:
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    frames = [int(s * FPS) for s in stills] if stills else range(10 ** 9)
    for fi in frames:
        t = fi / FPS
        if stills:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        else:
            raw = dec.stdout.read(W * H * 3)
            if len(raw) < W * H * 3: break
        im = Image.frombuffer("RGB", (W, H), raw).convert("RGBA")
        B = next((b for b in tl if b["t0"] <= t < b["t1"] + b["pad"]), None)
        layers = []
        cap = None
        for (cb, cards, spk, y, sz) in caps:
            if cb["t0"] - 0.1 <= t <= cb["t1"] + cb["pad"]:
                cap = G.caption(t, cards, y=y, speaker=spk, scol=G.RED if spk and spk.startswith("DR") else G.PAPER, size=sz)
                if cap: break
        if cap is not None: im.alpha_composite(bot if y > 1400 else band)
        for t0, d, fn in spec:
            if t0 <= t < t0 + d:
                L = fn(t - t0, d)
                if L is not None: layers.append(L)
        for L in layers: im.alpha_composite(L)
        if cap is not None: im.alpha_composite(cap)
        rgb = im.convert("RGB")
        if stills: rgb.save(f"{OUT}/still_{t:06.2f}.jpg", quality=90); continue
        enc.stdin.write(rgb.tobytes())
    if not stills: enc.stdin.close(); enc.wait(); dec.wait()

# ---------------------------------------------------------------- audio
def loud(f, a, b, out, target=-17):
    d = b - a
    flt = f"afade=t=in:d=0.15,afade=t=out:st={max(0, d - 0.45):.3f}:d=0.45,loudnorm=I={target}:TP=-1.5:LRA=11"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f, "-af", flt, "-ar", "48000", "-ac", "2", out], check=True)

def build_audio(tl, total):
    from concurrent.futures import ThreadPoolExecutor
    ins, flt = [], []; jobs = []
    for i, B in enumerate(tl):
        if B["kind"] == "vo":
            o = f"{OUT}/a{i:02d}.wav"
            jobs.append(["ffmpeg", "-v", "error", "-y", "-i", B["audio"][0], "-af", "loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", "48000", "-ac", "2", o]); B["afile"] = o
        else:
            fs = []
            for j, (s, a, b) in enumerate(B["parts"]):
                o = f"{OUT}/a{i:02d}_{j}.wav"; fs.append(o); loud(SRC[s], a, b, o, -17)
            B["afiles"] = fs
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda c: subprocess.run(c, check=True), jobs))
    n = 0; parts = []
    for B in tl:
        if B["kind"] == "vo": items = [(B["afile"], B["t0"])]
        else:
            items, tt = [], B["t0"]
            for f, (s, a, b) in zip(B["afiles"], B["parts"]): items.append((f, tt)); tt += b - a
        for f, t0 in items:
            ins += ["-i", f]; parts.append(f"[{n}:a]adelay={int(t0 * 1000)}|{int(t0 * 1000)}[v{n}]"); n += 1
    fc = ";".join(parts) + ";" + "".join(f"[v{k}]" for k in range(n)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={total:.3f}[out]"
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-ac", "2", "-t", f"{total:.3f}", f"{OUT}/voice.wav"], check=True)
    # one fresh cue (M1), three treatments: setup as written, the Austin turn pitched down/darker, the payoff from its later bars
    vo = {B.get("vo"): B for B in tl}
    c1, c2, c3 = vo["1"]["t0"] - 0.3, vo["8"]["t0"] - 1.0, vo["13a"]["t0"] - 0.6; end = total; M = f"{P}/music/M1.mp3"
    fc = (f"[0:a]atrim=0:{c2 - c1 + 2:.3f},afade=t=in:d=1.5,afade=t=out:st={c2 - c1:.3f}:d=2,adelay={int(c1 * 1000)}|{int(c1 * 1000)}[m1];"
          f"[1:a]asetrate=44100*0.89,aresample=48000,lowpass=f=3200,volume=1.7,atrim=0:{c3 - c2 + 1.5:.3f},afade=t=in:d=1.5,afade=t=out:st={c3 - c2:.3f}:d=1.5,adelay={int(c2 * 1000)}|{int(c2 * 1000)}[m2];"
          f"[2:a]atrim=70:{70 + end - c3:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.8,afade=t=out:st={end - c3 - 3:.3f}:d=3,adelay={int(c3 * 1000)}|{int(c3 * 1000)}[m3];"
          f"[m1][m2][m3]amix=inputs=3:normalize=0,volume=0.4,apad=whole_dur={total:.3f}[mus];"
          f"[mus][3:a]sidechaincompress=threshold=0.02:ratio=8:attack=40:release=450:makeup=1[duck];[duck]atrim=0:{total:.3f}[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "3", "-i", M, "-stream_loop", "3", "-i", M, "-stream_loop", "3", "-i", M, "-i", f"{OUT}/voice.wav",
                    "-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-ac", "2", f"{OUT}/music.wav"], check=True)
    SF = f"{P1}/sfx/"; ev = [("tvstatic", vo["1"]["t0"] - 0.35, 0.55)]
    cuts = cut_list(tl); last = -99; rot = ["whoosh1", "glitch1", "whoosh2", "glitch2"]; r = 0
    for c, k in cuts:
        if c - last >= 7: ev.append((rot[r % 4], c - 0.45, 0.35)); r += 1; last = c
    ev.append(("boom", vo["8"]["t0"] - 0.05, 0.5)); ev.append(("shutter", vo["2"]["t0"] + 0.3, 0.4)); ev.append(("shutter", vo["8"]["t0"] + 5.4, 0.35))
    h = [x for x in vo["13b"]["words"] if x[0].startswith("$21")]
    if h: ev.append(("ticker", h[0][1], 0.28))
    ev.append(("riser", vo["15"]["t1"] - 3.2, 0.3)); ev.append(("boom", vo["15"]["t1"] - 0.2, 0.45))
    ev.sort(key=lambda e: e[1]); ins, parts = ["-stream_loop", "-1", "-i", SF + "room.mp3"], [f"[0:a]atrim=0:{total:.3f},volume=0.10[r0]"]
    for k, (nm, t, g) in enumerate(ev, 1):
        ins += ["-i", SF + nm + ".mp3"]; parts.append(f"[{k}:a]volume={g},adelay={int(max(0, t) * 1000)}|{int(max(0, t) * 1000)}[s{k}]")
    fc = ";".join(parts) + ";[r0]" + "".join(f"[s{k}]" for k in range(1, len(ev) + 1)) + f"amix=inputs={len(ev) + 1}:normalize=0,apad=whole_dur={total:.3f},atrim=0:{total:.3f}[out]"
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[out]", "-ar", "48000", "-ac", "2", f"{OUT}/sfx.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/voice.wav", "-i", f"{OUT}/music.wav", "-i", f"{OUT}/sfx.wav", "-filter_complex",
                    "[0:a][1:a][2:a]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.0:LRA=11[out]", "-map", "[out]", "-ar", "48000", f"{OUT}/mix.wav"], check=True)

if __name__ == "__main__":
    tl, total = timeline(); step = sys.argv[1] if len(sys.argv) > 1 else "all"
    print(f"total {total:.1f}s, blocks {len(tl)}")
    if step == "plan":
        for B in tl: print(f"{B['t0']:7.2f}-{B['t1']:7.2f} {B['kind']:4s} {B.get('vo', B.get('spk'))}")
    if step in ("clips", "all"): print("clips", build_clips(tl))
    if step in ("base", "all"): build_base(tl)
    if step in ("trans", "all"):
        import premium; premium.W, premium.H = W, H
        premium.apply_transitions(f"{OUT}/base.mp4", f"{OUT}/base_tr.mp4", cut_list(tl), dur=0.5, crf=15)
    if step == "stills": overlay(tl, f"{OUT}/base_tr.mp4" if os.path.exists(f"{OUT}/base_tr.mp4") else f"{OUT}/base.mp4", None, stills=[float(x) for x in sys.argv[2:]])
    if step in ("over", "all"): overlay(tl, f"{OUT}/base_tr.mp4", f"{OUT}/video.mp4")
    if step in ("audio", "all"): build_audio(tl, total)
    if step in ("mux", "all"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", "/tmp/claude-0/s/851109951036/scratchpad/output/DrPhil_Part2_vertical.mp4"], check=True)
