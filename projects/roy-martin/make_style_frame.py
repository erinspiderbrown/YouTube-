import sys; sys.path.insert(0, "."); from rmgfx import *
SF = "/tmp/claude-0/s/851109951036/scratchpad/martin/sf/"
a = shade(grade(Image.open(SF + "hof_92.png"), bw=True, crop=(130, 0, 1800, 1080)), 0.92, "r")
a.paste(ledger([("1985", "Roy Martin", "20.13", "Roosevelt High · Dallas · stood 31 years", True),
                ("2016", "Noah Lyles", "20.09", "", False),
                ("2026", "Tate Taylor", "19.75", "", False)]), (0, 0), ledger([("1985", "Roy Martin", "20.13", "Roosevelt High · Dallas · stood 31 years", True), ("2016", "Noah Lyles", "20.09", "", False), ("2026", "Tate Taylor", "19.75", "", False)]))
b = grade(Image.open(SF + "hof_14.png"), crop=(160, 0, 1760, 900))
lt = lower_third("Roy Martin", "1985 national high school record, 200m"); b.paste(lt, (0, 0), lt)
c = shade(grade(Image.open(SF + "hof_92.png").filter(ImageFilter.GaussianBlur(14)), bw=True, crop=(130, 0, 1800, 1080)), 0.85, "l")
q = quote("You knew first place was gone. You tried to beat out the other guys for second.", "Michael Johnson, on racing Roy in high school"); c.paste(q, (0, 0), q)
for n, im in zip("abc", (a, b, c)): im.save(SF + f"sf_{n}.jpg", quality=92)
sheet = Image.new("RGB", (W, H * 3 + 40), (0, 0, 0))
for i, im in enumerate((a, b, c)): sheet.paste(im, (0, i * (H + 20)))
sheet.resize((W // 2, (H * 3 + 40) // 2)).save("style_frame.jpg", quality=90)
