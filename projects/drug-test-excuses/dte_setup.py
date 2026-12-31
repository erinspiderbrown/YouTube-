"""Link clips + transcripts into scratchpad dte/all, and turn Commons photos into graded 32 s clips (ph_*.mp4)."""
import os, json, subprocess, sys
P = "/home/user/YouTube-/projects/drug-test-excuses"; sys.path.insert(0, P)
from dte_look import grade
from PIL import Image
OUT = "/tmp/claude-0/s/851109951036/scratchpad/dte/all"; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(f"{P}/clips"):
    if f.endswith(".mp4") and not os.path.exists(f"{OUT}/{f}"): os.symlink(f"{P}/clips/{f}", f"{OUT}/{f}")
for f in os.listdir(f"{P}/tx"):
    if f.endswith(".json") and not f.startswith("ph_"):
        json.dump(json.load(open(f"{P}/tx/{f}")), open(f"{OUT}/{f[:-5]}_words.json", "w"))
segs = []   # powerhour windows ph_a (200 s) and ph_b (1320 s) -> absolute times
for nm, off in (("ph_a", 200.0), ("ph_b", 1320.0)):
    for s in json.load(open(f"{P}/tx/{nm}.json")):
        segs.append(dict(start=s["start"] + off, end=s["end"] + off, text=s["text"], words=[dict(w=w["w"], s=w["s"] + off, e=w["e"] + off) for w in s["words"]]))
json.dump(segs, open(f"{OUT}/powerhour_lawson_words.json", "w"))
def clip(im, name, dur=32):
    p = f"{OUT}/{name}.png"; im.convert("RGB").save(p)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", p, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(dur), "-r", "24",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", f"{OUT}/{name}.mp4"], check=True)
FOCUS = {"merritt_2012": (0, 0.05, 1, 0.62), "lawson_2018": (0, 0.05, 1, 0.55), "lawson_2018b": (0, 0.1, 1, 0.6), "merritt_osaka": (0, 0.02, 1, 0.42),
         "cas_door": (0, 0.0, 1, 0.55)}
for f in os.listdir(f"{P}/photos"):
    if not f.endswith(".jpg"): continue
    k = f[:-4]; im = Image.open(f"{P}/photos/{f}").convert("RGB")
    if k in FOCUS:
        x0, y0, x1, y1 = FOCUS[k]; im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
    if not os.path.exists(f"{OUT}/ph_{k}.mp4"): clip(grade(im), f"ph_{k}")
for s in ("wapo_cu", "tv4_cu", "gil_cu"):
    if not os.path.exists(f"{OUT}/ph_{s}.mp4"): clip(grade(Image.open(f"{P}/stills/{s}.png")), f"ph_{s}")
print(sorted(os.listdir(OUT)))
