import sys; sys.path.insert(0, "/home/user/YouTube-/projects/jerome-young")
from jy_look import *
S = "/tmp/claude-0/s/851109951036/scratchpad/jy/sf/"
jy = grade(fill43(Image.open(S + "gw_398.jpg")))
a = date_tag(lower_third(jy, "Jerome Young", "US 400 champion, 1998", k=0.35), "August 1998", "Goodwill Games, New York")
b = chapter_card(4, "The name nobody could see", "June 1999 to July 2000")
c = ledger(fill43(Image.open(S + "us_175.jpg")), "What they knew, and when", [
    ("Jun 26, 1999", "Wins the US title. Same-day test", "positive"),
    ("Jul 10, 2000", "Appeals panel clears him", "hidden"),
    ("Sep 29, 2000", "Runs the Olympic relay rounds", "gold"),
    ("Aug 27, 2003", "His name finally comes out", "exposed")])
dq = testimony(Image.open(S + "ap_28.jpg"), "asked about the 1999 positive test", "Yes, it's something that happened. But it's something that... I've moved on. It's something that's a closed door.", "Jerome Young to the LA Times, August 2003")
sheet = Image.new("RGB", (W, H), INK)
for i, im in enumerate([a, b, c, dq]):
    sheet.paste(im.resize((W // 2, H // 2), Image.LANCZOS), ((i % 2) * W // 2, (i // 2) * H // 2))
sheet.save("style_frames.jpg", quality=92)
for n, im in zip("abcd", [a, b, c, dq]): im.save(S + f"sf_{n}.jpg", quality=90)
