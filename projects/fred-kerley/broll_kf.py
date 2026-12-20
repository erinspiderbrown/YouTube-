"""B-roll beats per VO part for the Fred Kerley video (Dec 2026). Identity PHOTO FINISH vs COUNTDOWN (kf_kinds.py).
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
Sources: Enhanced Games' own Kerley documentary (egdoc), their track promo (egtrain) and science doc (egsci), the Enhanced
Games broadcast of the final (eg100, their own feed), a fan's phone video from the stands (fan993), a training partner's
POV video (povtrain), CITIUS MAG interviews (trials, noah965, noahcramp), a fan video of Noah (noahtrk).
No NBC/Peacock, Olympic, Worlds, Diamond League, NCAA, RunnerSpace or Flo footage.
Photos (ph_*) are Wikimedia Commons stills turned into depth-pull clips (tools/depth_still.py); credits in the description."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # hook: counted out, then two sub-10s in Vegas
    "1a": [("ph_p03", 0.0, BW), ("egdoc", 48.0, BW), ("egdoc", 258.0, BWS)],
    "1b": [("fan993", 30.0, SL), ("eg100", 11.0, SL), ("fan993", 44.0, {})],
    "1c": [("egdoc", 120.0, {}), ("egdoc", 156.0, SL)],
    "1d": [("egdoc", 246.0, SL), ("ph_p06", 0.0, {}), ("egtrain", 0.5, {})],
    # the ban
    "2a": [("egdoc", 198.0, BW), ("egsci", 297.0, {}), ("egdoc", 72.0, {})],
    "2b": [("ph_p00", 0.0, BW), ("egdoc", 204.0, BW)],
    "2c": [("ph_p01", 0.0, BW), ("egdoc", 216.0, {})],
    "2d": [("egdoc", 168.0, {}), ("egdoc", 258.0, BW)],
    "2e": [("egdoc", 240.0, SL)],
    # what a ban costs everybody else
    "3a": [("ph_p18", 0.0, BW), ("egdoc", 78.0, BW), ("egsci", 333.0, BW)],
    "3b": [("egtrain", 148.0, BW), ("egdoc", 205.0, BWS)],
    "3c": [("egdoc", 84.0, {}), ("egdoc", 252.0, SL)],
    # the Enhanced Games deal
    "4a": [("egtrain", 28.0, {}), ("egtrain", 36.0, {}), ("egsci", 27.0, {})],
    "4b": [("egdoc", 6.0, {}), ("egdoc", 90.0, {})],
    "4c": [("egsci", 162.0, {}), ("egdoc", 126.0, {}), ("egsci", 171.0, {}), ("egdoc", 132.0, {})],
    "4d": [("egtrain", 124.0, {}), ("egsci", 216.0, {}), ("povtrain", 50.0, {})],
    "4e": [("egtrain", 148.5, {}), ("eg100", 38.0, {})],
    # the race
    "5a": [("fan993", 3.0, {}), ("eg100", 0.5, {}), ("eg100", 5.0, SL)],
    "5b": [("fan993", 30.0, SL), ("fan993", 48.0, {}), ("eg100", 14.0, SL)],
    "5c": [("eg100", 32.0, {}), ("eg100", 42.0, BW)],
    "5d": [("ph_p19", 0.0, {}), ("ph_p22", 0.0, {})],
    "5e": [("ph_p20", 0.0, {}), ("ph_p21", 0.0, {})],
    "5f": [("egdoc", 247.0, SL), ("egdoc", 157.0, {})],
    # rhythm runner, Kishane
    "6a": [("egtrain", 44.0, {}), ("egtrain", 140.0, SL), ("egdoc", 100.0, {})],
    "6b": [("ph_p02", 0.0, {}), ("ph_p06", 2.0, {}), ("trials", 120.0, {})],
    "6c": [("ph_p13", 0.0, {}), ("ph_p14", 0.0, {})],
    "6d": [("ph_p14", 2.0, BW), ("ph_p13", 2.0, BW)],
    "6e": [("eg100", 12.0, SL), ("fan993", 50.0, {}), ("ph_p14", 3.0, BW)],
    # the team he has to make
    "7a": [("ph_p11", 0.0, {}), ("ph_p12", 0.0, {}), ("noahtrk", 0.5, {}), ("noahtrk", 8.0, SL)],
    "7a2": [("ph_p13", 3.0, BWS), ("ph_p14", 4.0, BW)],
    "7a3": [("ph_p15", 0.0, {}), ("ph_p16", 0.0, {}), ("ph_p17", 0.0, {})],
    "7b": [("ph_p18", 1.0, {}), ("noahtrk", 4.0, {})],
    "7c": [("ph_p03", 2.0, {}), ("ph_p00", 2.0, {})],
    "7d": [("ph_p01", 2.0, {}), ("ph_p02", 2.0, {}), ("ph_p04", 0.0, {})],
    "7e": [("ph_p03", 4.0, SL), ("noah965", 1.0, {})],
    "7e2": [("ph_p06", 3.0, {}), ("noah965", 7.0, {})],
    "7f": [("egdoc", 186.0, {}), ("egdoc", 248.0, {})],
    # the twist, the verdict
    "8a": [("egdoc", 199.0, BW), ("egdoc", 259.0, BW)],
    "8b": [("egdoc", 206.0, BWS), ("povtrain", 56.0, BW)],
    "8c": [("fan993", 52.0, {}), ("eg100", 30.0, {})],
    "8d": [("ph_p18", 2.0, {}), ("egtrain", 76.0, {})],
    "8e": [("egsci", 225.0, {}), ("egtrain", 124.5, {}), ("egdoc", 54.0, {}), ("egdoc", 249.0, SL)],
    "8f": [("egdoc", 158.0, {}), ("egdoc", 121.0, SL)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 12.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"egdoc": "Enhanced Games", "egtrain": "Enhanced Games", "egsci": "Enhanced Games", "eg100": "Enhanced Games broadcast",
          "fan993": "fan video · Las Vegas", "povtrain": "J Johnson Jr", "trials": "CITIUS MAG", "noah965": "CITIUS MAG",
          "noahcramp": "CITIUS MAG", "noahtrk": "fan video", "eg997": "fan video"}
for _p, _c in {"ph_p00": "Wikimedia Commons", "ph_p01": "Wikimedia Commons", "ph_p02": "Wikimedia Commons", "ph_p03": "Wikimedia Commons",
               "ph_p04": "Wikimedia Commons", "ph_p06": "Wikimedia Commons", "ph_p09": "Wikimedia Commons", "ph_p10": "Wikimedia Commons",
               "ph_p11": "Wikimedia Commons", "ph_p12": "Wikimedia Commons", "ph_p13": "Wikimedia Commons", "ph_p14": "Wikimedia Commons",
               "ph_p15": "Wikimedia Commons", "ph_p16": "Wikimedia Commons", "ph_p17": "Wikimedia Commons", "ph_p18": "Wikimedia Commons",
               "ph_p19": "Wikimedia Commons", "ph_p20": "Wikimedia Commons", "ph_p21": "Wikimedia Commons", "ph_p22": "Wikimedia Commons"}.items():
    TAGS_B[_p] = _c
# banned seconds: on-screen text cards / AI-overview screenshot / end cards; the NBC-bugged scoreboard at the end of noahtrk
BANNED_B = {"egdoc": [(22, 35), (275, 9999)], "egtrain": [(8, 20), (68, 76), (110, 123), (143, 147.5)],
            "egsci": [(0, 26), (45, 160), (360, 377)], "eg100": [(49, 9999)], "noahtrk": [(28.5, 9999)]}
CROPS_B = {"povtrain": "crop=iw:ih*0.84:0:ih*0.16"}   # the burned-in "POV" caption at the top
LAND_B = set()
