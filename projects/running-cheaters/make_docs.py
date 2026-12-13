"""Full-frame document graphics for the Kip Litton half, in the NO READ identity. Each is a GRAPHIC summarising the public
record (credited "Graphic · source: ..."), not a scan or screenshot. Unknown rows are drawn as blank bars, never invented.
Writes <REAL>/doc_*.png + 14 s mp4 (slow push done by the build's zoom)."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from rc_look import ASPH, BIB, BLUE, YEL, RED, DIM, disp, ital, mono, lab, course_line
W, H = 1920, 1080
OUT = "/tmp/claude-0/s/851109951036/scratchpad/rc/all"; os.makedirs(OUT, exist_ok=True)
PAPER = (236, 234, 228); INKD = (34, 36, 40); GREY = (190, 190, 186)
CRED = {}

def page(bg=PAPER):
    im = Image.new("RGB", (W, H), ASPH); d = ImageDraw.Draw(im)
    d.rectangle([220, 70, W - 220, H + 40], fill=bg)
    return im, d

def wwm():
    im, d = page(); x0 = 300
    d.text((x0, 120), "WEST WYOMING MARATHON", font=disp(66), fill=INKD)
    d.text((x0, 210), "JULY 3, 2010  ·  OVERALL RESULTS", font=mono(28), fill=(90, 92, 96))
    course_line(d, x0, 262, 1320)
    hdr = ["PL", "NAME", "TIME"]; xs = [x0, x0 + 120, x0 + 1150]; y = 300
    for h_, x in zip(hdr, xs): d.text((x, y), h_, font=mono(24, "SemiBold"), fill=(110, 112, 116))
    rows = [("1", "Kip Litton", "2:56:12")] + [(str(i), None, None) for i in range(2, 13)]
    named = {4: "Joseph Smith", 7: "Kevin Scott", 10: "Sue Johnson"}
    y = 350
    for pl, nm, tm in rows:
        i = int(pl); nm = nm or named.get(i)
        d.line([x0, y + 52, W - 300, y + 52], fill=(208, 206, 200), width=1)
        d.text((xs[0], y + 6), pl if i == 1 else "–", font=mono(30), fill=INKD)
        if nm: d.text((xs[1], y + 4), nm, font=lab(34, 600 if i == 1 else 500), fill=RED if i == 1 else INKD)
        else: d.rounded_rectangle([xs[1], y + 14, xs[1] + 260 + (i * 47) % 160, y + 36], 6, fill=(214, 212, 206))
        if tm: d.text((xs[2], y + 6), tm, font=mono(30, "SemiBold"), fill=RED)
        else: d.rounded_rectangle([xs[2], y + 14, xs[2] + 120, y + 36], 6, fill=(214, 212, 206))
        y += 56
    d.text((x0, y + 20), "+ 17 MORE FINISHERS", font=mono(24), fill=(110, 112, 116))
    CRED["doc_wwm"] = "Graphic · results as listed on the race's site, July 2010 · source: The New Yorker, LetsRun"
    return im

def server():
    im = Image.new("RGB", (W, H), ASPH); d = ImageDraw.Draw(im)
    d.text((W // 2, 170), "ONE SERVER", font=disp(96), fill=BIB, anchor="mm")
    course_line(d, W // 2 - 260, 240, 520)
    boxes = [("WEST WYOMING MARATHON", "race website · results page", 260), ("HIS DENTAL PRACTICE", "office website", 1060)]
    for t, s, x in boxes:
        d.rounded_rectangle([x, 380, x + 600, 560], 14, outline=BIB, width=3)
        d.text((x + 300, 445), t, font=mono(32, "SemiBold"), fill=BIB, anchor="mm")
        d.text((x + 300, 505), s, font=mono(24, "Regular"), fill=DIM, anchor="mm")
        d.line([x + 300, 560, W // 2, 760], fill=YEL, width=4)
    d.rounded_rectangle([W // 2 - 300, 760, W // 2 + 300, 900], 14, fill=(36, 39, 44), outline=RED, width=4)
    d.text((W // 2, 812), "SAME HOST", font=mono(40, "SemiBold"), fill=RED, anchor="mm")
    d.text((W // 2, 862), "race site and office site, one server", font=mono(22, "Regular"), fill=DIM, anchor="mm")
    CRED["doc_server"] = "Graphic · source: The New Yorker, \"Marathon Man,\" Aug 6, 2012"
    return im

def blog():
    im, d = page((246, 245, 241)); x0 = 320
    d.text((x0, 150), "RACE DIRECTOR'S BLOG  ·  DELAWARE MARATHON", font=mono(26), fill=(110, 112, 116))
    d.text((x0, 230), "Another Rosie Ruiz?", font=disp(140), fill=INKD)
    course_line(d, x0, 420, 900)
    for i in range(7):
        y = 500 + i * 62; d.rounded_rectangle([x0, y, x0 + 1180 - (i * 97) % 300, y + 22], 8, fill=(222, 220, 214))
    CRED["doc_blog"] = "Graphic · source: Wayne Kursh, race director blog, 2010"
    return im

def newyorker():
    im = Image.new("RGB", (W, H), ASPH); d = ImageDraw.Draw(im)
    d.text((W // 2, 300), "THE NEW YORKER  ·  AUGUST 6, 2012", font=mono(30), fill=DIM, anchor="mm")
    d.text((W // 2, 450), "Marathon Man", font=disp(170), fill=BIB, anchor="mm")
    course_line(d, W // 2 - 300, 570, 600)
    d.text((W // 2, 650), "by Mark Singer", font=ital(56), fill=(214, 214, 208), anchor="mm")
    CRED["doc_newyorker"] = "Graphic · The New Yorker, Aug 6, 2012"
    return im

def rosie_after():
    im = Image.new("RGB", (W, H), ASPH); d = ImageDraw.Draw(im); x0 = 380
    d.text((x0, 170), "ROSIE RUIZ  ·  AFTER BOSTON", font=mono(30, "SemiBold"), fill=YEL)
    course_line(d, x0, 220, 1160)
    rows = [("APR 25, 1980", "New York time voided", "VOIDED"), ("APR 29, 1980", "Boston title taken", "STRIPPED"),
            ("1982", "~$60,000 taken from employer", "CHARGED"), ("1983", "Miami · 2 kilos of cocaine", "ARRESTED"),
            ("JULY 8, 2019", "dies at 66 · never admits it", "")]
    y = 300
    for dt, ev, st in rows:
        d.text((x0, y), dt, font=mono(32), fill=DIM); d.text((x0 + 330, y - 4), ev, font=lab(40, 560), fill=BIB)
        if st:
            f = mono(28, "SemiBold"); tw = f.getlength(st); xr = W - 380
            d.rectangle([xr - tw - 22, y - 4, xr, y + 40], outline=RED, width=3); d.text((xr - tw - 11, y), st, font=f, fill=RED)
        d.line([x0, y + 70, W - 380, y + 70], fill=(60, 64, 70), width=1); y += 110
    CRED["doc_rosie"] = "Graphic · sources: NYT, AP, Boston Globe"
    return im

for name_, fn in (("doc_wwm", wwm), ("doc_server", server), ("doc_blog", blog), ("doc_newyorker", newyorker), ("doc_rosie", rosie_after)):
    p = f"{OUT}/{name_}.png"; fn().save(p)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "14", "-i", p, "-f", "lavfi", "-t", "14", "-i", "anullsrc=r=48000:cl=stereo",
                    "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", f"{OUT}/{name_}.mp4"], check=True)
json.dump(CRED, open(f"{OUT}/doc_credits.json", "w"), indent=1); print("ok", list(CRED))
