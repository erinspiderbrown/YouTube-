"""Document B-roll for the paperwork chapters (identity "The Sealed Transcript").
Each clip is a typed page lying on a dark desk, slow camera push. These are GRAPHICS that summarise the public record
(credited on screen as "Graphic · source: ..."), not scans of the real documents.
Out: <REAL>/doc_*.mp4 (12 s, 1920x1080, 24 fps)."""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from jy_look import mono, disp, data, PAPER, INK, OX, BRASS, DIM, BAR
REAL = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s/851109951036/scratchpad/jy/all"
PW, PH = 1500, 1940

DOCS = {
 "doc_sample": ("DRUG CONTROL · SAMPLE RECORD", [
    ("Event", "USA Outdoor Championships"), ("Place", "Eugene, Oregon"), ("Date", "June 26, 1999"),
    ("Discipline", "Men 400 m · 1st place · 44.24"), ("Athlete", "@@@@@@@@@@@@@@"), ("", ""),
    ("A sample", "POSITIVE · nandrolone"), ("B sample", "POSITIVE · confirmed"), ("", ""),
    ("Class", "anabolic steroid"), ("Sanction", "2 years (rules in force, 1999)")], "Graphic · source: CAS 2004/A/628 · LA Times, Aug 27, 2003"),
 "doc_panel": ("USATF DOPING APPEALS BOARD", [
    ("Matter", "Athlete @@@@@@@@@@@@@@"), ("Hearing", "closed · confidential"), ("Panel ruling", "March 2000 · suspended"),
    ("Appeal", "July 10, 2000"), ("", ""), ("Finding", "negative test 2 weeks before"), ("", "negative test 6 days after"),
    ("", "\"reasonable doubt\""), ("", ""), ("Decision", "SUSPENSION OVERTURNED"), ("Name released", "NO")], "Graphic · source: CAS 2004/A/628 · LA Times"),
 "doc_cas03": ("COURT OF ARBITRATION FOR SPORT", [
    ("Parties", "IAAF  v.  USA Track & Field"), ("Ruling", "January 2003"), ("", ""),
    ("Question", "must USATF name athletes"), ("", "cleared after positive tests?"), ("", ""),
    ("Cases", "13 positives · 1996 – 2000"), ("Names", "@@@@@@@@@@@@@@"), ("", ""), ("Answer", "NO DISCLOSURE REQUIRED")],
    "Graphic · source: LA Times · AP, 2003"),
 "doc_cas04": ("COURT OF ARBITRATION FOR SPORT", [
    ("Case", "CAS 2004/A/628"), ("Parties", "IAAF  v.  USATF & Jerome Young"), ("Award", "June 28, 2004"), ("", ""),
    ("Finding", "appeals board decision ERRONEOUS"), ("", "doping offence · June 26, 1999"), ("", ""),
    ("Ineligible", "June 26, 1999 – June 25, 2001"), ("", "\"should not have been eligible to"), ("", "compete in any competition\"")],
    "Graphic · source: CAS 2004/A/628"),
 "doc_ban": ("U.S. ANTI-DOPING AGENCY", [
    ("Athlete", "Jerome Young · 400 m"), ("Test", "July 23, 2004 · Paris"), ("Substance", "recombinant EPO"), ("", ""),
    ("Offence", "SECOND"), ("Announced", "November 10, 2004"), ("", ""), ("Sanction", "LIFETIME INELIGIBILITY")],
    "Graphic · source: USADA, Nov 10, 2004"),
 "doc_trial": ("UNITED STATES v. TREVOR GRAHAM", [
    ("Court", "U.S. District Court · San Francisco"), ("Date", "May 22, 2008"), ("Witness", "Jerome Young"), ("", ""),
    ("Testimony", "told to use drugs by Graham"), ("", "after joining his group in 1999"), ("", ""),
    ("Drugs", "growth hormone · EPO"), ("Source", "Graham · Angel Heredia"), ("Admitted", "lied to agents · lied to grand jury")],
    "Graphic · source: AP · SF Chronicle, May 2008"),
 "doc_admit": ("U.S. ANTI-DOPING AGENCY", [
    ("Athlete", "Jerome Young · of Raleigh, NC"), ("Date", "June 17, 2008"), ("", ""),
    ("Admission", "EPO · human growth hormone"), ("Since", "1999"), ("", ""),
    ("Results", "DISQUALIFIED from January 1, 1999"), ("Medal", "2003 world 400 m gold · returned")],
    "Graphic · source: USADA, June 17, 2008"),
}

def page(head, rows):
    im = Image.new("RGB", (PW, PH), (226, 229, 232)); d = ImageDraw.Draw(im, "RGBA")
    for y in range(0, PH, 3): d.line([0, y, PW, y], fill=(0, 0, 0, 4))
    d.text((120, 120), head, font=mono(34, 600), fill=INK)
    d.line([120, 190, PW - 120, 190], fill=INK + (200,), width=3)
    d.text((PW - 120, 120), "PAGE 1", font=mono(24), fill=DIM, anchor="ra")
    y = 290; lh = 112
    for i, (k, v) in enumerate(rows):
        d.text((150, y + lh / 2), str(i + 1), font=mono(22), fill=DIM, anchor="rm")
        d.text((190, y + lh / 2), k, font=mono(30, 500), fill=(70, 76, 86), anchor="lm")
        if "@" in v:
            pre = v.split("@")[0]; x0 = 560
            if pre: d.text((560, y + lh / 2), pre, font=mono(36, 460), fill=INK, anchor="lm"); x0 = 560 + d.textlength(pre, font=mono(36, 460)) + 10
            bb = (x0, y + 26, x0 + 520, y + lh - 26); d.rectangle(bb, fill=BAR); d.line([bb[0], bb[1], bb[2], bb[1]], fill=BRASS, width=3)
        else:
            col = OX if v.isupper() and len(v) > 3 else INK
            d.text((560, y + lh / 2), v, font=mono(36, 650 if col == OX else 460), fill=col, anchor="lm")
        y += lh
    d.line([175, 270, 175, y + 20], fill=OX + (90,), width=2); d.line([181, 270, 181, y + 20], fill=OX + (90,), width=2)
    return im

def scene(pg):
    bg = Image.new("RGB", (2400, 1350), (14, 17, 24))
    sh = Image.new("L", (PW + 200, PH + 200), 0); ImageDraw.Draw(sh).rectangle([100, 100, PW + 100, PH + 100], fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(40))
    p = pg.rotate(-3.2, expand=True, fillcolor=(14, 17, 24), resample=Image.BICUBIC)
    scale = 1500 / p.height * 0.98; p = p.resize((int(p.width * scale), int(p.height * scale)), Image.LANCZOS)
    x, y = 1200 - p.width // 2 + 120, 120
    bg.paste((0, 0, 0), (x - 60, y - 40), sh.resize((p.width + 120, p.height + 120)))
    bg.paste(p, (x, y))
    # light falloff
    v = Image.new("L", bg.size, 0); ImageDraw.Draw(v).ellipse([200, -200, 2300, 1500], fill=255); v = v.filter(ImageFilter.GaussianBlur(220))
    return Image.composite(bg, Image.new("RGB", bg.size, (6, 7, 10)), v)

if __name__ == "__main__":
    os.makedirs(REAL, exist_ok=True); cred = {}
    for k, (head, rows, src) in DOCS.items():
        png = f"{REAL}/{k}.png"; scene(page(head, rows)).save(png)
        n = 12 * 24
        vf = (f"scale=3840:-2,zoompan=z='1.0+0.10*on/{n}':x='iw/2-(iw/zoom/2)+on*1.2':y='ih*0.22-(ih/zoom*0.22)+on*1.6':d={n}:s=1920x1080:fps=24,"
              "eq=contrast=1.04")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-vf", vf,
                        "-t", "12", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", f"{REAL}/{k}.mp4"], check=True)
        cred[k] = src; print(k)
    import json; json.dump(cred, open(f"{REAL}/doc_credits.json", "w"), indent=1)
