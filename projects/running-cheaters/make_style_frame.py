import sys; sys.path.insert(0, "/home/user/YouTube-/projects/running-cheaters")
from rc_look import *
P = "/home/user/YouTube-/projects/running-cheaters/stills/"
S = "/tmp/claude-0/s/851109951036/scratchpad/rc/"
out = []

# 1 chapter card
c = chapter(1, "The Mystery Woman", "BOSTON  ·  APRIL 21, 1980")
ph = grade(Image.open(P + "wreath.jpg")).resize((620, 349), Image.LANCZOS)
c.paste(ph, (1150, 640)); dd = ImageDraw.Draw(c); course_line(dd, 1150, 999, 620)
dd.text((1150, 1026), "FRAME 0001  ·  FIRST WOMAN ACROSS THE LINE", font=mono(20, "Regular"), fill=DIM)
out.append(c)

# 2 split table over the W50 running shot
im = shade(grade(Image.open(P + "w50.jpg")), "right", 0.85, 0.6).convert("RGBA")
d = ImageDraw.Draw(im)
split_table(d, 1180, 170, [("5K", None), ("10K", None), ("HALF", None), ("30K", None), ("40K", None), ("FINISH", "2:31:56")], "BIB W50  ·  OFFICIAL CHECKPOINTS")
im.alpha_composite(bib("W50", 0.7, "RUIZ, R."), (1180, 640))
frame_counter(d, 1980, "HBO, NOT SO GREAT MOMENTS IN SPORTS (1985)")
out.append(im.convert("RGB"))

# 3 quote over her wreath face
im = shade(grade(Image.open(P + "wreath.jpg")), "left", 0.88, 0.7)
d = ImageDraw.Draw(im)
quote(d, 120, 330, "I'm not sure what intervals are. What are they?", "ROSIE RUIZ  ·  MINUTES AFTER “WINNING”", w=820)
frame_counter(d, 2156, "WBZ ARCHIVE, APRIL 21, 1980")
out.append(im)

# 4 Litton: Missoula finish, ring + chip reads
im = shade(grade(Image.open(P + "missoula.jpg")), "left", 0.93, 0.66).convert("RGBA")
d = ImageDraw.Draw(im)
pn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pn).rectangle([80, 170, 800, 760], fill=ASPH + (200,))
im.alpha_composite(pn.filter(ImageFilter.GaussianBlur(18))); d = ImageDraw.Draw(im)
ring(d, (1000, 330, 1300, 1010))
split_table(d, 120, 200, [("START", "2 MIN AFTER GUN"), ("COURSE PHOTOS", "!NONE"), ("SEEN PASSING", "!NOBODY"), ("FINISH", "6TH OVERALL")], "BIB 759  ·  MISSOULA 2010", w=640)
d.text((120, 640), "DISQUALIFIED", font=disp(84), fill=RED)
frame_counter(d, 759, "KIPLITTONBLOG / RACE FINISH CAM")
out.append(im.convert("RGB"))

sheet = Image.new("RGB", (W, H), ASPH)
for i, f in enumerate(out):
    f.save(S + f"sf{i+1}.jpg", quality=92)
    sheet.paste(f.resize((W // 2, H // 2), Image.LANCZOS), ((i % 2) * W // 2, (i // 2) * H // 2))
sheet.save("/home/user/YouTube-/projects/running-cheaters/style_frames.jpg", quality=90)
print("ok")
