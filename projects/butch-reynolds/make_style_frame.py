import sys; sys.path.insert(0, "/home/user/YouTube-/projects/butch-reynolds")
from br_look import *
P = "/home/user/YouTube-/projects/butch-reynolds/stills/"; out = []
# 1 chapter card with the Zurich celebration inset
c = chapter(1, "Forty-Three Twenty-Nine", "WORLD RECORD, 400 M  ·  AUGUST 17, 1988", "Lee Evans, 43.86, stood for 20 years")
ph = Image.open(P + "z88b.jpg").crop((19, 0, 633, 480)); ph = grade(ph.resize((1382, 1080), Image.LANCZOS).crop((0,0,1382,1080)).resize((1920,1080))).resize((1382,1080), Image.LANCZOS)
c = Image.new("RGB", (W, H), INK); mk = Image.fromarray((np.clip(np.linspace(-0.15, 1.3, 1382), 0, 1) ** 1.6 * 255).astype(np.uint8)[None, :].repeat(1080, 0)); c.paste(ph, (538, 0), mk); c = shade(c, "left", 0.6, 0.6).convert("RGBA"); d = ImageDraw.Draw(c)
d.text((140, 250), "EXHIBIT 01", font=court(30, True), fill=TAG); d.text((136, 300), "Forty-Three Twenty-Nine", font=disp(150), fill=WHITE)
rule(d, 140, 500, 900, PAPER, 200); d.text((140, 524), "WORLD RECORD, 400 M  ·  AUGUST 17, 1988", font=court(26), fill=DIM); d.text((140, 570), "Lee Evans, 43.86, stood for 20 years", font=court(26), fill=PAPER); out.append(c.convert("RGB"))
# 2 specimen labels H5 vs H6 with red pen ring
im = Image.new("RGBA", (W, H), INK + (255,)); d = ImageDraw.Draw(im)
caption(d, 140, 110, "LABORATORY REPORT", "Sample collected after the meet  ·  August 12, 1990", "As described in Reynolds v. IAAF, 23 F.3d 1110 (6th Cir. 1994)")
im.alpha_composite(specimen("H5", "REYNOLDS, H.  ·  400 M"), (180, 420))
im.alpha_composite(specimen("H6", "NOT REYNOLDS"), (760, 420)); d = ImageDraw.Draw(im)
pen_ring(d, (730, 390, 1210, 680)); d.text((1250, 470), "circled", font=ital(84), fill=RED); d.text((1250, 560), "POSITIVE, on 2 lab documents", font=court(28), fill=PAPER)
source(d, "SOURCE: SPORTS ILLUSTRATED, JUNE 8, 1992"); out.append(im.convert("RGB"))
# 3 quote over Butch on the podcast
im = shade(grade(Image.open(P + "bolt_cu.jpg")), "left", 0.95, 0.62); d = ImageDraw.Draw(im)
quote(d, 100, 300, "There's no way you going to get due process when the entity you're fighting is the judge, the jury, and the prosecutor.", "BUTCH REYNOLDS  ·  THE BOLT PODCAST", w=860, sz=70)
out.append(im)
# 4 the judgment, typed then struck
im = Image.new("RGBA", (W, H), INK + (255,)); d = ImageDraw.Draw(im)
d.rounded_rectangle([340, 120, 1580, 960], 6, fill=PAPER)
d.text((420, 190), "UNITED STATES DISTRICT COURT", font=court(30, True), fill=INK)
d.text((420, 236), "SOUTHERN DISTRICT OF OHIO", font=court(26), fill=INK)
d.line([(420, 290), (1500, 290)], fill=INK, width=2)
d.text((420, 320), "REYNOLDS v. INTERNATIONAL AMATEUR", font=court(28), fill=INK)
d.text((420, 360), "ATHLETIC FEDERATION", font=court(28), fill=INK)
d.text((420, 440), "JUDGMENT  ·  DECEMBER 3, 1992", font=court(26, True), fill=INK)
d.text((410, 520), "$27,356,008", font=disp(190), fill=INK)
strike(d, 410, 640, 1400, 10)
d.text((420, 760), "VACATED  ·  MAY 17, 1994  ·  NO PERSONAL JURISDICTION", font=court(28, True), fill=RED)
d.text((420, 810), "Amount ever paid to Reynolds:  $0", font=court(28), fill=INK)
source(d, "23 F.3d 1110 (6TH CIR. 1994)"); out.append(im.convert("RGB"))
sheet = Image.new("RGB", (W, H), INK)
for i, f in enumerate(out):
    f.save(f"/tmp/claude-0/s/851109951036/scratchpad/br_sf{i+1}.jpg", quality=92)
    sheet.paste(f.resize((W // 2, H // 2), Image.LANCZOS), ((i % 2) * W // 2, (i // 2) * H // 2))
sheet.save("/home/user/YouTube-/projects/butch-reynolds/style_frames.jpg", quality=90); print("ok")
