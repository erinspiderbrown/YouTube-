"""Three style frames for the Lolo Jones look (hype cover / results board / quote)."""
import sys; sys.path.insert(0, "/home/user/YouTube-/projects/lolo-jones")
from lj_look import *
from PIL import Image, ImageDraw, ImageFilter
PH = "/tmp/claude-0/s/851109951036/scratchpad/lolo/ph/"
OUT = "/tmp/claude-0/s/851109951036/scratchpad/lolo/sf/"
import os; os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080

# 1 HYPE: magazine-cover moment
im = grade(cover(Image.open(PH + "p40.jpg"), fx=0.5, fy=0.18), sat=1.05, con=1.08, vig=0.5)
im = flash(im, 1580, 210, 120, 0.9); im = flash(im, 300, 860, 70, 0.6)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(ov)
for x in range(0, 900):  # left darkening for type
    g.line((x, 0, x, H), fill=(6, 6, 8, int(200 * (1 - x / 900) ** 1.6)))
im = Image.alpha_composite(im.convert("RGBA"), ov); d = ImageDraw.Draw(im)
d.text((110, 300), "The face", font=P(150), fill=CREAM)
d.text((110, 455), "of the Games", font=P(150), fill=CREAM)
hairline(d, 116, 650, 700)
d.text((116, 676), "Red Bull. Asics. Oakley. McDonald\u2019s. P&G.", font=Q(46), fill=GOLD)
d.text((116, 736), "Magazine covers before a single Olympic medal.", font=Q(40), fill=(220, 214, 204))
credit(d, "Photo: KDSanders / CC BY-SA 3.0")
im.convert("RGB").save(OUT + "sf1_hype.jpg", quality=93)

# 2 RESULTS: the board
bg = grade(cover(Image.open(PH + "p38.jpg"), fx=0.3, fy=0.3), sat=0.0, con=1.15, bright=0.55, vig=0.6)
im = bg.convert("RGBA")
panel = Image.new("RGBA", (1100, 660), (4, 4, 5, 238)); im.alpha_composite(panel, (780, 170))
d = ImageDraw.Draw(im)
d.text((820, 200), "2008 Olympic final \u00b7 100m hurdles", font=M(26, 380), fill=MUTE)
rows = [("1", "HARPER", "12.54"), ("\u00b7", "", ""), ("7", "JONES", "12.72")]
y = 260
for i, (p, n, t) in enumerate(rows):
    lit = AMBER if i != 1 else AMBER_OFF
    panel_t = dot_text(f"{p} {n:<7}{t:>6}" if n else "1", M(84, 700), pitch=7, lit=lit, cols=146)
    im.alpha_composite(panel_t, (812, y)); y += panel_t.height + 22
big = dot_text("0 MEDALS", M(120, 800), pitch=7, lit=AMBER, cols=146)
im.alpha_composite(big, (812, y + 10))
d.text((820, 750), "Led the race until hurdle 9.", font=Q(44), fill=CREAM)
credit(d, "Photo: Ragnar Singsaas / CC BY-SA 2.0")
im.convert("RGB").save(OUT + "sf2_board.jpg", quality=93)

# 3 QUOTE: her own words, on screen
bg = cover(Image.open(PH + "p27.jpg"), fx=0.5, fy=0.5).filter(ImageFilter.GaussianBlur(14))
bg = grade(bg, sat=0.6, con=1.0, bright=0.38, vig=0.5); im = bg.convert("RGBA"); d = ImageDraw.Draw(im)
d.text((170, 300), "\u201c", font=P(220), fill=GOLD)
d.text((300, 400), "He said I made the Olympic team", font=Q(84), fill=CREAM)
d.text((300, 500), "off of my looks.\u201d", font=Q(84), fill=CREAM)
hairline(d, 306, 640, 560)
d.text((306, 664), "Lolo Jones, on the New York Times column, 2012", font=M(24, 380), fill=MUTE)
credit(d, "Photo: Anthony Quintano / CC BY 2.0")
im.convert("RGB").save(OUT + "sf3_quote.jpg", quality=93)

sheet = Image.new("RGB", (W, H * 3)); [sheet.paste(Image.open(OUT + f), (0, i * H)) for i, f in enumerate(["sf1_hype.jpg", "sf2_board.jpg", "sf3_quote.jpg"])]
sheet.resize((W // 2, H * 3 // 2)).save(OUT + "sheet.jpg", quality=90)
print("ok")
