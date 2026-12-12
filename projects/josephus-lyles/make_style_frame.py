import sys; sys.path.insert(0, "/home/user/YouTube-/projects/josephus-lyles")
from jl_look import *
S = "/tmp/claude-0/s/851109951036/scratchpad/jl/sf/"
om = Image.open(S + "omat.png").convert("RGB")
om = om.crop((0, 0, 1440, 810)).resize((W, H), Image.LANCZOS)
a = lower_third(grade(om), "Josephus Lyles", "Noah's little brother, 2023")
b = chapter_card(2, "The prodigy", "2014 to 2016")
race = grade(Image.open(S + "race.png").convert("RGB").resize((W, H)))
c = compare(race, [("2016", "Trials 4th, World U20 gold", "Torn quad, no Trials"),
                   ("2019", "World champion, 200", "Out in the US semis"),
                   ("2022", "World champion, 19.31", "19.93, 5th at nationals"),
                   ("2024", "Olympic gold, 100", "Semis, both events")])
dq = quote(grade(Image.open(S + "doc.png").convert("RGB").resize((W, H))),
           "I was like comparing myself to him... he's achieved all this, I'm training just as hard as him.", "Josephus Lyles, 2023")
dq = year_tag(dq, "2019", "World Championships")
sheet = Image.new("RGB", (W, H), NIGHT)
for i, im in enumerate([a, b, c, dq]):
    sheet.paste(im.resize((W // 2, H // 2), Image.LANCZOS), ((i % 2) * W // 2, (i // 2) * H // 2))
sheet.save("/home/user/YouTube-/projects/josephus-lyles/style_frames.jpg", quality=92)
for n, im in zip("abcd", [a, b, c, dq]): im.save(S + f"sf_{n}.jpg", quality=90)
