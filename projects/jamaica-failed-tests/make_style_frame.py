"""Style frames for identity v2 "PRESS" (jm_kinds.py)."""
import sys; sys.path.insert(0, "/home/user/YouTube-/projects/jamaica-failed-tests")
from PIL import Image
import jm_kinds as J
from jm_look import grade
P = "/home/user/YouTube-/projects/jamaica-failed-tests"; S = "/tmp/claude-0/s/851109951036/scratchpad"
def bg(p): return grade(Image.open(f"{P}/{p}")).convert("RGBA")
from PIL import ImageFilter
def fr(p, ov, blur=0):
    b = bg(p) if p else None
    if p and blur: b = b.filter(ImageFilter.GaussianBlur(blur))
    b = b if p else Image.new("RGBA", (1920, 1080), (0, 0, 0, 255)); b.alpha_composite(ov); return b.convert("RGB")
PH = {n: f"{P}/photos/port_{k}.png" for n, k in (("Usain Bolt", "bolt"), ("Ben Johnson", "benj"), ("Yohan Blake", "blake"), ("Asafa Powell", "asafa"),
      ("Nesta Carter", "carter"), ("Steve Mullings", "mullings"), ("Shelly-Ann Fraser-Pryce", "safp"), ("Veronica Campbell-Brown", "vcb"), ("Briana Williams", "briana"))}
frames = [
    fr("stills/asafa_smile.png", J.case(4, 9, 5, "Asafa Powell", 2013, "National Trials", "Oxilofrine", "18 months, cut to 6")),
    fr("stills/london_fans.png", J.calendar(4, 9, "JADCO out-of-competition tests, 2012", [("Feb", 29), ("Mar", 31), ("Apr", 30), ("May", 31), ("Jun", 30), ("Jul", 27)], [], "Five months before London.", count=1), 18),
    fr("stills/bolt_wr.png", J.quote(3, 8, "I've proven to the world that you can be great without doping.", "Usain Bolt, August 2017")),
    fr(None, J.circle(6, 12, "Usain Bolt", [("Ben Johnson", "1988, 1993"), ("Yohan Blake", "2009"), ("Asafa Powell", "2013"), ("Nesta Carter", "2008 retest"),
        ("Steve Mullings", "2004, 2011"), ("Shelly-Ann Fraser-Pryce", "2010"), ("Veronica Campbell-Brown", "2013, cleared"), ("Briana Williams", "2019, no ban")], "The fastest of all of them never did.", PH)),
    fr("stills/asafa_smile.png", J.iname(2, 6, "Asafa Powell", "World record holder, 2005 to 2008", "9.74 in Rieti")),
    fr("stills/london_fans.png", J.medals(4, 9, "Jamaica at the Olympics, all sports", [("2008 Beijing", 11, 6, 0), ("2012 London", 12, 4, 1), ("2016 Rio", 11, 6, 0), ("2020 Tokyo", 9, 4, 0), ("2024 Paris", 6, 1, 0)], "Beijing count before the 2017 relay disqualification"), 18),
]
for i, f in enumerate(frames): f.save(f"{S}/jm2_sf{i+1}.jpg", quality=92)
sheet = Image.new("RGB", (1920, 1620))
for i, f in enumerate(frames): sheet.paste(f.resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
sheet.save(f"{P}/style_frames_v2.jpg", quality=90); print("ok")
