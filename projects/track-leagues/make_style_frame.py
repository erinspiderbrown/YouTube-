"""Style frames for the track-leagues doc (THE BOOKS). Writes style_frames.jpg (2x2)."""
import sys, subprocess; sys.path.insert(0, "/home/user/YouTube-/projects/track-leagues")
from PIL import Image
import tl_look as L
S = "/tmp/claude-0/s/851109951036/scratchpad/tl"
def fr(src, t, vf="scale=1920:1080"):
    p = f"{S}/sheet/_{src}_{t}.png"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{S}/src/{src}.mp4","-frames:v","1","-vf",vf,p],check=True)
    return Image.open(p).convert("RGB")
k = fr("gst_kingston1500", 60)
a = L.entry_card(L.room(k, dark=0.33), 7, "Grand Slam Track", "2025\u20132025", "Michael Johnson\u2019s league. Four meets promised, three held.", closed=1.0)
o = fr("oldfield_doc", 210, "crop=620:470:8:5,scale=1440:1080,pad=1920:1080:240:0")
o = L.grade(o)
bg = L.room(o, dark=0.30); bg.paste(o.crop((240, 0, 1680, 1080)), (240, 0))
b = L.lower_third(bg, "Brian Oldfield", "Shot put, International Track Association", "Threw 75 ft on May 10, 1975. Never ratified.")
b = L.source_tag(b, "Shot Putting with the Big \u201cO\u201d \u00b7 archive")
pg = L.ledger_sheet("Grand Slam Track", "Top unsecured creditors \u00b7 Chapter 11, filed Dec. 11, 2025",
  [("Sydney McLaughlin-Levrone", "$356,250", False), ("Gabby Thomas", "$249,375", False), ("Kenny Bednarek", "$225,000", False),
   ("Marileidy Paulino", "$211,875", False), ("Melissa Jefferson-Wooden", "$190,625", False)],
  total=("Total liabilities", "$40.6M"), hl=None)
c = L.source_tag(L.sheet_shot(pg), "Grand Slam Track Chapter 11 filing, top-20 unsecured creditors, Dec. 2025")
d = L.timeline([(1973, 1976, "International Track Association", "Pro tour, 34 world bests never ratified"),
  (1999, 1999, "Track & Field Association", "One meet, 3,184 fans"),
  (2014, 2024, "American Track League", "Meets run out of a camper"),
  (2016, 2017, "TrackTown Summer Series", "Four teams, a draft, then nothing"),
  (2025, 2025, "Grand Slam Track", "$40.6M in liabilities")])
for n, im in zip("abcd", (a, b, c, d)): im.save(f"{S}/sf_{n}.jpg", quality=92)
g = Image.new("RGB", (1920, 1080)); [g.paste(im.resize((960, 540), Image.LANCZOS), ((i % 2) * 960, (i // 2) * 540)) for i, im in enumerate((a, b, c, d))]
g.save("/home/user/YouTube-/projects/track-leagues/style_frames.jpg", quality=92); print("ok")
