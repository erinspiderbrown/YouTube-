"""Photo clips (Wikimedia Commons, credits in photos/credits.json) and Docket document stills -> scratchpad/br/all/ph_*.mp4.
Documents are re-typed summaries of real filings/rulings (citations and dates from research.md), shown as typed sheets."""
import sys, os, subprocess, json
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
P = "/home/user/YouTube-/projects/butch-reynolds"; sys.path.insert(0, P)
from br_look import INK, PAPER, RED, TAG, DIM, WHITE, disp, ital, court, lab, grade, fill
OUT = "/tmp/claude-0/s/851109951036/scratchpad/br/all"; W, H = 1920, 1080

def clip(im, name, dur=9):
    p = f"{OUT}/{name}.png"; im.convert("RGB").save(p)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", p, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(dur), "-r", "24",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", f"{OUT}/{name}.mp4"], check=True)

def photo(src, name, focus=None):
    im = Image.open(f"{P}/photos/{src}.jpg").convert("RGB")
    if focus:   # crop box fraction (x0,y0,x1,y1) before fill
        x0, y0, x1, y1 = focus; im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
    clip(grade(im), name)

def sheet(lines, head, sub, stamp=None, rot=-1.2, red_lines=()):
    """typed court sheet on a dark desk"""
    bg = Image.new("RGB", (W, H), INK); d0 = ImageDraw.Draw(bg)
    for y in range(H): d0.line([0, y, W, y], fill=tuple(int(c * (0.75 + 0.45 * (1 - abs(y - 540) / 540))) for c in INK))
    pw, ph = 1180, 1500; pg = Image.new("RGBA", (pw, ph), PAPER + (255,)); d = ImageDraw.Draw(pg)
    n = np.random.default_rng(4).normal(0, 4, (ph, pw, 1)); a = np.asarray(pg).astype(np.float32); a[..., :3] += n
    pg = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(pg)
    d.text((pw / 2, 90), head, font=court(34, True), fill=INK, anchor="ma")
    d.text((pw / 2, 140), sub, font=court(26), fill=INK, anchor="ma")
    d.line([100, 200, pw - 100, 200], fill=INK, width=2)
    y = 250
    for i, ln in enumerate(lines):
        big = ln.startswith("#"); s = ln.lstrip("#")
        f = court(64, True) if big else court(30)
        d.text((110 if not big else pw / 2, y), s, font=f, fill=RED if i in red_lines else INK, anchor="la" if not big else "ma")
        y += 96 if big else 50
    if stamp:
        st = Image.new("RGBA", (560, 150), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
        ds.rounded_rectangle([4, 4, 555, 145], 10, outline=RED + (230,), width=7); ds.text((280, 75), stamp, font=court(64, True), fill=RED + (230,), anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC); pg.alpha_composite(st, (pw - st.width - 60, y + 30))
    sh = Image.new("RGBA", (pw + 80, ph + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([40, 40, pw + 40, ph + 40], fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(pg, (40, 40))
    sh = sh.rotate(rot, expand=True, resample=Image.BICUBIC)
    out = bg.convert("RGBA"); out.alpha_composite(sh, ((W - sh.width) // 2, 40)); return out

def sign():
    im = Image.new("RGB", (W, H), (34, 36, 40)); d = ImageDraw.Draw(im)
    for y in range(H): d.line([0, y, W, y], fill=(int(30 + 18 * y / H), int(32 + 16 * y / H), int(37 + 14 * y / H)))
    card = Image.new("RGBA", (900, 520), PAPER + (255,)); dc = ImageDraw.Draw(card)
    dc.text((450, 120), "WORLD RECORD", font=court(44, True), fill=INK, anchor="ma")
    dc.text((450, 190), "43.86", font=disp(260), fill=RED, anchor="ma")
    sh = Image.new("RGBA", (980, 600), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([40, 40, 940, 560], fill=(0, 0, 0, 160))
    sh = sh.filter(ImageFilter.GaussianBlur(18)); sh.alpha_composite(card, (40, 40)); sh = sh.rotate(2, expand=True, resample=Image.BICUBIC)
    o = im.convert("RGBA"); o.alpha_composite(sh, ((W - sh.width) // 2, (H - sh.height) // 2)); return o

if __name__ == "__main__":
    for src, nm, fc in [("scotus", "ph_scotus", None), ("scotus2", "ph_doors", (0, 0.15, 1, 0.75)), ("stevens", "ph_stevens", (0, 0, 1, 0.75)),
                        ("evans", "ph_evans", None), ("mj", "ph_mj", None), ("ohiostadium", "ph_osu", None), ("akron", "ph_akron", None),
                        ("kinneary", "ph_court", None), ("louis2", "ph_monaco", None)]:
        photo(src, nm, fc)
    clip(sign(), "ph_sign")
    clip(sheet(["Re: H. Reynolds, United States", "Event: Herculis meet, August 12, 1990", "Finding: nandrolone, A and B samples", "",
                "#SUSPENDED", "#2 YEARS"], "IAAF", "Doping control · announcement, November 1990", None, -1.0, (4, 5)), "ph_ban")
    clip(sheet(["Claimant: Harry \"Butch\" Reynolds", "Arbitrator found strong evidence that", "the A and B samples came from", "two different people,",
                "and neither was Reynolds.", "", "#EXONERATED"], "AMERICAN ARBITRATION ASSOCIATION", "Decision · June 1991", None, 1.0, (6,)), "ph_aaa")
    clip(sheet(["Panel: 3 arbitrators", "Hearing: about 2 hours", "Decision: 7 pages", "Appeal: none", "",
                "#BAN UPHELD"], "IAAF ARBITRATION PANEL", "May 1992", None, -1.3, (5,)), "ph_iaaf")
    clip(sheet(["REYNOLDS v. INTERNATIONAL AMATEUR", "ATHLETIC FEDERATION", "505 U.S. 1301", "Stevens, Circuit Justice", "",
                "Application to vacate stay", "#GRANTED"], "SUPREME COURT OF THE UNITED STATES", "June 20, 1992", None, 0.8, (6,)), "ph_order")
    clip(sheet(["REYNOLDS v. IAAF", "Default judgment for plaintiff", "IAAF did not appear", "\"ill will and a spirit of revenge\"", "",
                "#$27,356,008"], "U.S. DISTRICT COURT · S.D. OHIO", "December 3, 1992", None, -0.9, (5,)), "ph_judg")
    clip(sheet(["REYNOLDS v. IAAF", "23 F.3d 1110 (6th Cir. 1994)", "No personal jurisdiction over the IAAF", "Judgment vacated", "",
                "#$0"], "U.S. COURT OF APPEALS · SIXTH CIRCUIT", "May 17, 1994", "REVERSED", 1.1, (5,)), "ph_appeal")
    print("ok")
