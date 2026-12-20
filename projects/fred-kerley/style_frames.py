"""Three style frames for the Fred Kerley look (photo finish / ban countdown / quote)."""
import sys; sys.path.insert(0, "/home/user/YouTube-/projects/fred-kerley")
from kf_look import *
from PIL import Image, ImageDraw, ImageFilter
FR = "/tmp/claude-0/s/851109951036/scratchpad/kerley/fr/"
OUT = "/tmp/claude-0/s/851109951036/scratchpad/kerley/sf/"
W, H = 1920, 1080

# 1 FINISH: the 9.93 in the prelims (fan video of the board)
src = Image.open(FR + "sb_50.jpg"); src = src.crop((0, 0, src.width, int(src.height * 0.55)))
im = grade(cover(src, fx=0.5, fy=0.3), sat=0.8, con=1.1, bright=0.62, vig=0.6)
im = shade(im, "left", 1500, 255); d = ImageDraw.Draw(im, "RGBA")
d.text((110, 250), "Prelims", font=M(30), fill=MUTE)
d.text((100, 290), "9.93", font=B(330, 820, 72), fill=ICE)
X = ruler(d, 110, 900, 760)
finish_line(d, int(X(9.93)), 640, 800)
d.text((int(X(9.93)) + 14, 650), "Kerley", font=M(24, True), fill=CYAN)
d.text((112, 830), "First real race in almost a year. +1.7 wind.", font=M(26), fill=ICE)
credit(d, "Fan video, Enhanced Games, Las Vegas")
im.convert("RGB").save(OUT + "sf1_finish.jpg", quality=93)

# 2 COUNTDOWN: the ban clock
im = grade(cover(Image.open(FR + "doc_16.jpg"), fx=0.62, fy=0.3), sat=0.55, con=1.1, bright=0.85, vig=0.5)
im = shade(im, "left", 1150, 235); d = ImageDraw.Draw(im, "RGBA")
d.text((110, 200), "Ban ends", font=M(30), fill=MUTE)
d.text((100, 240), "Aug 11, 2027", font=B(170, 800, 74), fill=ICE)
d.text((112, 450), "Three missed tests. Two years.", font=M(28), fill=AMBER)
timeline(d, 120, 1000, 720, [(2025.62, "Suspended", AMBER, True), (2026.4, "Enhanced Games", CYAN, False),
                             (2027.61, "Free", AMBER, True), (2028.5, "LA trials", ICE, False)])
credit(d, "Enhanced Games documentary")
im.convert("RGB").save(OUT + "sf2_countdown.jpg", quality=93)

# 3 QUOTE: his own words
bg = cover(Image.open(FR + "doc_268.jpg"), fx=0.7, fy=0.4).filter(ImageFilter.GaussianBlur(10))
im = grade(bg, sat=0.5, con=1.0, bright=0.42, vig=0.5).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
d.line((170, 330, 170, 640), fill=CYAN + (255,), width=3)
d.text((210, 330), "\u201cI\u2019m him. Who gonna", font=Q(96), fill=ICE)
d.text((210, 450), "stop me besides myself?\u201d", font=Q(96), fill=ICE)
d.text((212, 600), "Fred Kerley, Enhanced Games documentary", font=M(24), fill=MUTE)
im.convert("RGB").save(OUT + "sf3_quote.jpg", quality=93)

sheet = Image.new("RGB", (W, H * 3)); [sheet.paste(Image.open(OUT + f), (0, i * H)) for i, f in enumerate(["sf1_finish.jpg", "sf2_countdown.jpg", "sf3_quote.jpg"])]
sheet.resize((W // 2, H * 3 // 2)).save(OUT + "sheet.jpg", quality=90)
print("ok")
