"""B-roll beats per VO part for the Obadele Thompson video (Dec 2026). Identity TAILWIND & PLAQUE (otl_kinds.py).
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
Sources: CBC Barbados documentary "Oba's Drive" (odoc: 1990-94 school/CARIFTA file footage, 2000 homecoming), a VHS reel of his
school races 1992-97 (ohs), a 1996 CBS local-news piece with the actual 9.69 race (o969), Drake Relays Hall of Fame fan video (ohof),
SportsMax 2021 interview (osmax), Nation News interviews 2019/2023 (on19, on23), CBC Barbados 2025 (ocbc, webcam seconds only).
No NBC/Peacock, Olympic, Worlds, Diamond League, NCAA, RunnerSpace or Flo footage: odoc 0-55, 1413-2785 and 2860+ are never used.
Photos (ph_*) are Wikimedia Commons stills turned into depth-pull clips (tools/depth_still.py); credits in the description."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # hook: the legend
    "1a": [("o969", 3.0, SL), ("ph_oba00", 0.0, {}), ("odoc", 1205.0, {})],
    "1b": [("odoc", 2812.0, {}), ("odoc", 2833.0, {}), ("odoc", 2818.0, {}), ("ohs", 1215.0, {})],
    "1c": [("ph_med", 0.0, {}), ("odoc", 2839.0, {})],
    "1d": [("ohs", 495.0, {}), ("odoc", 725.0, SL), ("ph_1993", 0.0, {})],
    # the prodigy
    "2a": [("odoc", 130.0, {}), ("odoc", 245.0, {}), ("ohs", 45.0, {}), ("odoc", 545.0, {})],
    "2b": [("odoc", 665.0, {}), ("ph_1993", 2.0, {}), ("odoc", 1025.0, {})],
    "2c": [("ohs", 540.0, {}), ("ohs", 588.0, {})],
    # the race
    "3a": [("odoc", 1322.0, {}), ("odoc", 1205.0, SL), ("ohs", 1305.0, {})],
    "3b": [("o969", 2.2, SL)],
    "3b2": [("o969", 6.6, SL)],
    "3c": [("o969", 12.5, {}), ("o969", 3.0, BWS)],
    "3d": [("o969", 8.0, SL), ("ohs", 900.0, {})],
    "3e": [("odoc", 1085.0, SL), ("ohs", 1170.0, {})],
    "3f": [("o969", 14.0, {}), ("ohs", 945.0, {})],
    "3g": [("ohs", 1215.0, {}), ("o969", 4.5, BWS)],
    "3h": [("ph_oba00", 3.0, {}), ("ohs", 1225.0, {})],
    # the cost
    "4a": [("odoc", 1210.0, BW), ("ohs", 450.0, BW)],
    "4b": [("odoc", 905.0, BWS), ("ph_1993", 4.0, BW), ("ohs", 1260.0, {})],
    "4c": [("ohs", 360.0, SL), ("ohs", 405.0, {})],
    "4d": [("ohof", 4.0, SL), ("ohof", 25.0, {}), ("ohs", 675.0, {})],
    # pro: on the world stage, fourth twice
    "5a": [("odoc", 1205.0, {}), ("ohs", 720.0, {}), ("ohs", 1170.0, SL)],
    "5b": [("ohs", 810.0, {}), ("odoc", 845.0, {})],
    "5b2": [("odoc", 1210.0, BWS), ("ohs", 450.0, BW)],
    "5c": [("ohs", 1035.0, {}), ("ph_oba00", 1.0, {})],
    # Sydney 2000
    "6a": [("ph_fin1", 0.0, {}), ("ph_oba00", 2.0, {}), ("ph_fin2", 0.0, {})],
    "6b": [("ph_fin2", 3.0, SL), ("ph_fin1", 4.0, {})],
    "6c": [("ph_med", 2.0, {}), ("odoc", 2838.0, {})],
    "6d": [("odoc", 2791.0, {}), ("odoc", 2797.0, {}), ("odoc", 2803.0, {}), ("odoc", 2825.0, {})],
    # Humpty Dumpty years
    "7a": [("odoc", 1212.0, BW), ("ph_oba00", 4.0, BW), ("ohs", 405.0, BWS)],
    "7b": [("ph_fin1", 6.0, {}), ("osmax", 300.0, {})],
    "7c": [("ohs", 1305.0, BW), ("osmax", 650.0, {})],
    # legacy
    "8a": [("osmax", 750.0, {}), ("on19", 60.0, {}), ("osmax", 620.0, {})],
    "8b": [("on23", 20.0, {}), ("on23", 100.0, {}), ("osmax", 700.0, {})],
    "8c": [("on19", 200.0, {}), ("odoc", 2812.0, {})],
    "8d": [("o969", 3.0, SL), ("ph_med", 4.0, {}), ("odoc", 2833.0, {}), ("ph_oba00", 5.0, SL)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 12.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"odoc": "CBC Barbados · Oba's Drive", "ohs": "archive VHS · 1992-97", "o969": "CBS local news · 1996",
          "ohof": "fan video · Drake Relays", "osmax": "SportsMax", "on19": "Nation News", "on23": "Nation News", "ocbc": "CBC Barbados"}
for _p in ("ph_1993", "ph_fin1", "ph_fin2", "ph_med", "ph_oba00"): TAGS_B[_p] = "Wikimedia Commons"
# banned seconds: Olympic/NCAA/Worlds broadcasts inside the documentary, the host, credits; the title card of the VHS reel;
# the Olympic broadcast inside the CBC 2025 piece; the reporter stand-up/graphics of the news piece are fine
BANNED_B = {"odoc": [(0, 58), (355, 372), (1413, 2786), (2859, 9999)], "ohs": [(0, 42)], "ocbc": [(9.5, 53.5)],
            "ohof": [(0, 3.5), (8.0, 8.5)]}
CROPS_B = {}
LAND_B = set()
