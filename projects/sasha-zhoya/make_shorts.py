"""3 vertical shorts (1080x1920) cut from the final Sasha Zhoya master.
Each window is snapped to whole sentences (whisper segments of the master, cut in the gap between segments),
16:9 picture centred on a blurred copy, Ten Barriers hook on top (mono mint kicker, Syne chalk title),
burned word captions under the picture (French soundbites keep their own burned English subs),
end line "FULL STORY ON MY CHANNEL".
python3 make_shorts.py MASTER.mp4 OUTDIR [N ...]"""
import sys, os, re, json, subprocess, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FONTS = os.path.join(HERE, "../../tools/fonts")
master, out = sys.argv[1], sys.argv[2]; only = [int(x) for x in sys.argv[3:]]
os.makedirs(out, exist_ok=True)
SHORTS = [
    (1, (130.4, 167.0), "SYDNEY · APRIL 2019 · AGE 16", "He cleared 5.56 at 16"),
    (2, (337.0, 425.0), "NAIROBI · AUGUST 2021 · AGE 19", "The 12.72 that stopped the sport"),
    (3, (804.8, 880.0), "SASHA ZHOYA · 2026", "So where did he go?"),
]
FIX = [("Zoya", "Zhoya"), ("Zoia", "Zhoya"), ("Sasha's Oya", "Sasha Zhoya"), ("Nairobe", "Nairobi"), ("Le Ezra", "Le'Ezra"), ("Jacobi", "Ja'Kobe"), ("co -hosting", "co-hosting"), ("12-7", "12.7")]

# French soundbites already carry burned English subtitles: no captions over them
sys.path.insert(0, HERE)
import zhoya_build as B
B.build_edl()
NOCAP = [(B.SB_START(s), B.SB_START(s) + s["dur"]) for s in B.SOUNDBITES if s.get("en")]

def run(c): subprocess.run(c, check=True)
def at(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
from faster_whisper import WhisperModel
M = WhisperModel("small.en", device="cpu", compute_type="int8")
def words(a, b):
    wav = os.path.join(out, "_w.wav")
    run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", master, "-ac", "1", "-ar", "16000", "-y", wav])
    w = wave.open(wav); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    segs, _ = M.transcribe(x, word_timestamps=True, vad_filter=True)
    return [dict(s=s.start + a, e=s.end + a, w=[(ww.start + a, ww.end + a, ww.word.strip()) for ww in s.words]) for s in segs]

HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kick,IBM Plex Mono SemiBold,46,&H00C4E07F,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,8,80,80,250,1
Style: Title,Syne,112,&H00EEF2F4,&H000000FF,&H00000000,&H64000000,1,0,0,0,100,100,-1,0,1,0,3,8,70,70,320,1
Style: Cap,Syne,84,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,4,2,8,80,80,1290,1
Style: End,IBM Plex Mono SemiBold,36,&H00C4E07F,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,3,0,1,0,0,2,80,80,170,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for n, (a0, b0), kick, title in SHORTS:
    if only and n not in only: continue
    segs = words(a0 - 4, b0 + 4)
    # start: gap before the first segment that starts at/after a0-0.6; end: gap after the last segment ending by b0+0.6
    i = next(k for k, s in enumerate(segs) if s["s"] >= a0 - 0.6)
    j = max(k for k, s in enumerate(segs) if s["e"] <= b0 + 0.6)
    a = (segs[i - 1]["e"] + segs[i]["s"]) / 2 if i > 0 else segs[i]["s"] - 0.15
    a = max(a, segs[i]["s"] - 0.4)
    b = min(segs[j]["e"] + 0.5, segs[j + 1]["s"] - 0.05) if j + 1 < len(segs) else segs[j]["e"] + 0.5
    dur = b - a
    ev = [f"Dialogue: 0,{at(0)},{at(dur)},Kick,,0,0,0,,{kick}", f"Dialogue: 0,{at(0)},{at(dur)},Title,,0,0,0,,{title}",
          f"Dialogue: 0,{at(max(0, dur - 4))},{at(dur)},End,,0,0,0,,{{\\fad(400,0)}}FULL STORY ON MY CHANNEL"]
    W0 = [list(w) for s in segs[i:j + 1] for w in s["w"] if not any(x - 0.1 <= w[0] <= y + 0.1 for x, y in NOCAP)]
    W = []
    for w in W0:   # glue split numbers ("5 .56", "under -20") and restore hurdle times whisper wrote as 1272
        w[2] = re.sub(r"\b1([23])(\d\d)\b", r"1\1.\2", w[2])
        if W and w[2][:1] in ".-" and w[2][1:2].isdigit(): W[-1][2] += w[2]; W[-1][1] = w[1]
        else: W.append(w)
    k = 0
    while k < len(W):   # 3-word caption chunks
        ch = W[k:k + 3]; t = " ".join(w[2] for w in ch)
        for f, r in FIX: t = t.replace(f, r)
        s0 = ch[0][0] - a; e0 = (W[k + 3][0] if k + 3 < len(W) else ch[-1][1] + 0.3) - a
        e0 = min(e0, ch[-1][1] - a + 0.6)
        ev.append(f"Dialogue: 1,{at(max(0, s0))},{at(min(dur, e0))},Cap,,0,0,0,,{t.upper()}")
        k += 3
    ass = os.path.join(out, f"short{n}.ass"); open(ass, "w").write(HDR + "\n".join(ev) + "\n")
    fc = (f"[0:v]fade=t=in:st=0:d=0.2,fade=t=out:st={dur - 0.5:.3f}:d=0.5,split[x][y];"
          f"[x]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:4,eq=brightness=-0.42:saturation=0.6[bg];"
          f"[y]scale=1080:-2[fg];[bg][fg]overlay=0:620,ass={ass}:fontsdir={FONTS}[v]")
    run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{dur:.3f}", "-i", master, "-filter_complex", fc,
         "-map", "[v]", "-map", "0:a", "-af", f"afade=t=in:st=0:d=0.15,afade=t=out:st={dur - 0.6:.3f}:d=0.6",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-r", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", "-y", os.path.join(out, f"Zhoya_short{n}.mp4")])
    print(n, f"{a:.2f}-{b:.2f}", round(dur, 1), "s")
