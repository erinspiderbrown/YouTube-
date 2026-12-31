"""Link clips + transcripts into scratchpad jm/all, turn Commons photos and stills into graded 32 s clips (ph_*.mp4)."""
import os, json, subprocess, sys
P = "/home/user/YouTube-/projects/jamaica-failed-tests"; sys.path.insert(0, P)
from jm_look import grade
from PIL import Image
OUT = "/tmp/claude-0/s/851109951036/scratchpad/jm/all"; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(f"{P}/footage"):
    if f.endswith(".mp4") and not os.path.exists(f"{OUT}/{f}"): os.symlink(f"{P}/footage/{f}", f"{OUT}/{f}")
for f in os.listdir(f"{P}/tr"):
    if f.endswith(".json"): json.dump(json.load(open(f"{P}/tr/{f}")), open(f"{OUT}/{f[:-5]}_words.json", "w"))
def clip(im, name, dur=32):
    p = f"{OUT}/{name}.png"; im.convert("RGB").save(p)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", p, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(dur), "-r", "24",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", f"{OUT}/{name}.mp4"], check=True)
FOCUS = {"blake2": (0, 0.0, 1, 0.55), "bolt1": (0, 0.0, 1, 0.5), "briana2": (0, 0.0, 1, 0.75), "safp1": (0, 0, 1, 1)}
for f in os.listdir(f"{P}/photos_raw"):
    if not f.endswith(".jpg"): continue
    k = f[:-4]; im = Image.open(f"{P}/photos_raw/{f}").convert("RGB")
    if k in FOCUS:
        x0, y0, x1, y1 = FOCUS[k]; im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
    if not os.path.exists(f"{OUT}/ph_{k}.mp4"): clip(grade(im), f"ph_{k}")
for s in ("asafa_cu", "bolt_wr", "carter_team", "vcb_cu", "asafa_smile", "christie_cu"):
    if not os.path.exists(f"{OUT}/ph_{s}.mp4"): clip(grade(Image.open(f"{P}/stills/{s}.png")), f"ph_{s}")
print(len(os.listdir(OUT)))
