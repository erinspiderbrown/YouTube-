"""8 vertical shorts (1080x1920, <2 min) cut from the final East Germany video (GDR_2026.mp4).
Each short = whole-sentence pieces of the master (times in the final cut), 16:9 picture centred on a blurred copy,
AKTE-style hook on top (IBM Plex Mono kicker in red, Fraunces title in ivory), burned word captions from captions.srt
under the picture (soundbites keep their own burned subtitles), end line "Full story on my channel".
python3 make_shorts.py MASTER.mp4 OUTDIR [N ...]"""
import sys, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); FONTS = os.path.join(HERE, "../../tools/fonts")
master, out = sys.argv[1], sys.argv[2]; only = [int(x) for x in sys.argv[3:]]
SHORTS = [
    (1, [(0.0, 95.9)], "EAST GERMANY · 1985", "A world record that's stood for 41 years"),
    (2, [(179.6, 276.2)], "EAST GERMANY · THE PILL", "They told kids it was vitamins"),
    (3, [(282.2, 380.3)], "EAST GERMANY · 1974", "The top-secret plan to dope a whole country"),
    (4, [(380.6, 481.2)], "EAST GERMANY · THE LAB", "How they never failed a drug test"),
    (5, [(554.7, 668.0)], "EAST GERMANY · THE MEDALS", "17 million people beat America"),
    (6, [(669.0, 720.45), (769.4, 823.85)], "RICA REINISCH · AGE 15", "Three Olympic golds at 15. Then this."),
    (7, [(1021.9, 1135.6)], "HEIDI KRIEGER · SHOT PUT", "“They killed Heidi”"),
    (8, [(1163.2, 1275.7)], "INES GEIPEL · SPRINTER", "The sprinter the Stasi wanted “on ice”"),
]
FIX = [(r"\bwit'", "with"), (r"\bDat's\b", "That's"), (r"\bdat's\b", "that's"), (r"'round\b", "around"), (r"'em\b", "them"),
       (r"\bOo-tuh\b", "Ute"), (r"\bI'ma\b", "I'm gonna"), (r"\bthey own\b", "their own")]
def ts2s(x):
    h, m, r = x.split(":"); return int(h) * 3600 + int(m) * 60 + float(r.replace(",", "."))
CUES = []
for b in open(os.path.join(HERE, "captions.srt")).read().strip().split("\n\n"):
    L = b.split("\n"); a, e = [ts2s(x) for x in L[1].split(" --> ")]; t = " ".join(L[2:])
    for k, v in FIX: t = re.sub(k, v, t)
    CUES.append((a, e, t))
def at(t):
    s = int(t // 3600); m = int(t % 3600 // 60); return f"{s}:{m:02d}:{t % 60:05.2f}"
HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kick,IBM Plex Mono SemiBold,42,&H003440C4,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,8,80,80,230,1
Style: Title,Fraunces 144pt SemiBold,108,&H00DBE7ED,&H000000FF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,0,3,8,70,70,310,1
Style: Cap,Space Grotesk,74,&H00FFFFFF,&H000000FF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,4,2,8,70,70,1300,1
Style: End,IBM Plex Mono SemiBold,36,&H00DBE7ED,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,3,0,1,0,0,2,80,80,170,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def run(c): subprocess.run(c, check=True)
for n, pieces, kick, title in SHORTS:
    if only and n not in only: continue
    dur = sum(b - a for a, b in pieces)
    ev = [f"Dialogue: 0,{at(0)},{at(dur)},Kick,,0,0,0,,{kick}", f"Dialogue: 0,{at(0)},{at(dur)},Title,,0,0,0,,{title}",
          f"Dialogue: 0,{at(max(0, dur - 4))},{at(dur)},End,,0,0,0,,{{\\fad(400,0)}}FULL STORY ON MY CHANNEL"]
    off = 0.0
    for a, b in pieces:
        for ca, ce, t in CUES:
            if ce > a + 0.05 and ca < b - 0.05:
                s, e = max(ca, a) - a + off, min(ce, b) - a + off
                ev.append(f"Dialogue: 1,{at(s)},{at(e)},Cap,,0,0,0,,{t}")
        off += b - a
    ass = os.path.join(out, f"short{n}.ass"); open(ass, "w").write(HDR + "\n".join(ev) + "\n")
    parts = []
    for i, (a, b) in enumerate(pieces):
        p = os.path.join(out, f"s{n}_p{i}.mp4"); d = b - a
        fi = 0.15 if i == 0 else 0.3; fo = 0.7 if i == len(pieces) - 1 else 0.3
        vf = f"fade=t=in:st=0:d={fi}" + (f",fade=t=out:st={d - 0.3:.3f}:d=0.3" if i < len(pieces) - 1 else f",fade=t=out:st={d - 0.5:.3f}:d=0.5")
        run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{a:.3f}", "-i", master, "-t", f"{d:.3f}", "-vf", vf,
             "-af", f"afade=t=in:st=0:d={fi},afade=t=out:st={d - fo:.3f}:d={fo}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14",
             "-c:a", "aac", "-b:a", "256k", "-y", p])
        parts.append(p)
    lst = os.path.join(out, f"s{n}.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(out, f"s{n}_join.mp4")
    run(["ffmpeg", "-nostdin", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-y", joined])
    fc = (f"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:4,eq=brightness=-0.42:saturation=0.6[bg];"
          f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:600,ass={ass}:fontsdir={FONTS}[v]")
    run(["ffmpeg", "-nostdin", "-v", "error", "-i", joined, "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264",
         "-preset", "medium", "-crf", "19", "-r", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
         "-y", os.path.join(out, f"GDR_short{n}.mp4")])
    for p in parts + [joined]: os.remove(p)
    print(n, round(dur, 1), "s")
