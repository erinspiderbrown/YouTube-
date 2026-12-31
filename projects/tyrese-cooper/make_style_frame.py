"""Cooper style frames (Photo Finish identity): renders the real graphics kinds over real frames."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageEnhance
import cooper_kinds as C
S = "/tmp/claude-0/s/851109951036/scratchpad/tc/sf"; os.makedirs(S, exist_ok=True)
def bg(p, b=1.0):
    im = Image.open(p).convert("RGB").resize((1920, 1080), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(0.9)).enhance(1.08)
    return ImageEnhance.Brightness(im).enhance(b).convert("RGBA")
def lb(im):
    from PIL import ImageDraw
    d = ImageDraw.Draw(im); d.rectangle((0, 0, 1920, 138), fill=(0, 0, 0, 255)); d.rectangle((0, 942, 1920, 1080), fill=(0, 0, 0, 255)); return im
P = "page_d31-1"
os.system(f"cp docs/d31-1.png docs/{P}.png 2>/dev/null")
F = [
 ("A_chapter", None, ("chapter", 1.9, 4, "02", "The Fastest Kid in America", "Miami Gardens · 2015 – 2017", False, "s4523")),
 ("B_number", f"{S}/race.png", ("number", 1.6, 3.5, "45.23", "400 meters · age 16", "AAU Junior Olympics · Houston · Aug 6, 2016")),
 ("C_docket", None, ("docket", 3.6, 6, P, [(75, 572, 548, 582), (75, 627, 548, 637), (75, 682, 408, 692)], "Doc 31 · Factual proffer · Dec 10, 2021", True, (300, 620), 1.5)),
 ("D_stamp", f"{S}/court.png", ("date", 2.0, 4, "06/30/2020  13:37:00", "Mobile One · 798 NW 183rd St · Miami Gardens", True, "CAM 01")),
 ("E_quote", f"{S}/court.png", ("quote", 2.6, 5, "He was able to actually run away because he's unfortunately so fast.", "Prosecutor · Detention hearing · March 9, 2021", "unfortunately so fast.")),
 ("F_iname", f"{S}/int.png", ("iname", 1.6, 4, "Tyrese Cooper", "Age 17", "New Balance Nationals · 2017")),
 ("G_splits", f"{S}/r2019.png", ("splits", 3.4, 5, [("45.94", 45.94, "freshman · 2016", False), ("45.23", 45.23, "age 16 · 2016", False), ("47.19", 47.19, "state final · 2019", True)], 45.0, 47.5, "His 400 meters")),
]
tiles = []
for nm, b, spec in F:
    base = bg(b, 0.8) if b else Image.new("RGBA", (1920, 1080), C.INK + (255,))
    if nm == "B_number": base = lb(base)
    base.alpha_composite(C.K.KINDS[spec[0]](spec[1], spec[2], *spec[3:]))
    base.alpha_composite(C.source(1, 3, "Fan video · Houston 2016" if nm == "B_number" else ("US v. Cooper, S.D. Fla." if nm in ("C_docket", "E_quote") else "")))
    out = f"{S}/{nm}.jpg"; base.convert("RGB").save(out, quality=92); tiles.append(out)
print("\n".join(tiles))
