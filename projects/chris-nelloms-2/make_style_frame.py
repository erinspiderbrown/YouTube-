"""Style frames for Nelloms 2 (THE RECORD). Writes style_frames.jpg (2x2) and the four frames."""
import sys; sys.path.insert(0, "/home/user/YouTube-/projects/chris-nelloms-2")
from PIL import Image
import nl2_look as L
S = "/tmp/claude-0/s/851109951036/scratchpad/nl2"
import subprocess
def fr(src, t):
    p = f"{S}/sheet/_{src}_{t}.png"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{S}/src/{src}.mp4","-frames:v","1","-vf","crop=960:720:160:0",p],check=True)
    return Image.open(p)
f1 = fr("k90_400", 50); f2 = fr("k90_400", 142); f3 = fr("wug93", 100)
a = L.question_card(L.night_bg(f1, dark=0.36), 1, "Who shot him?", "August 2, 1992 · around 2 a.m. · Trotwood, Ohio")
b = L.floating_archive(f2, drift=0.3); b = L.lower_third(b, "Chris Nelloms", "Dunbar High School, age 18", "ESPN · June 1990"); b = L.source_tag(b, "ESPN · Keebler International, 1990")
pg, pos = L.court_page(["IN THE COURT OF APPEALS OF OHIO", "SECOND APPELLATE DISTRICT", "MONTGOMERY COUNTY"],
  ["STATE OF OHIO, Plaintiff-Appellee,", "v.", "CHRISTOPHER R. NELLOMS, Defendant-Appellant.", "", "C.A. Case No. 18421", "", "The trial court stated at resentencing:",
   "\"The Court of Appeals, however, did not say those", "crimes were not committed.\"", "", "The jury found that the force that you used", "against the victim was the psychological control", "that a parent has over a child ..."],
  cite="Opinion rendered June 1, 2001")
c = L.doc_shot(pg, pos, 7, prog=1.0)
c = L.source_tag(c, "State v. Nelloms, Ohio App. 2d Dist., June 1, 2001")
d = L.quote_card(L.night_bg(f3, dark=0.28), "There was evidence. I just want people to know that I'm not a liar.", "His daughter, then 19", "Dayton Daily News · August 13, 2006")
for n, im in zip("abcd", (a, b, c, d)): im.save(f"{S}/sf_{n}.jpg", quality=92)
g = Image.new("RGB", (1920, 1080)); [g.paste(im.resize((960, 540), Image.LANCZOS), ((i % 2) * 960, (i // 2) * 540)) for i, im in enumerate((a, b, c, d))]
g.save("/home/user/YouTube-/projects/chris-nelloms-2/style_frames.jpg", quality=92); print("ok")
