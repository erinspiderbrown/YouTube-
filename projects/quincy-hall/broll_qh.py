"""B-roll beats per VO part for "What Happened To Quincy Hall?" (Dec 2026).
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
Sources: fan-shot Paris 2024 400m final from the stands (arz_final), fan-shot 2024 Trials heat (Seth Jenny Athletics),
fan-shot 2026 Texas A&M meet (lonestar26), CITIUS Trials mixed zone, Gamecocks 2019, Waymaker talk, Nightcap, B/R grill clip,
USA TODAY, family watch party (KSHB, no network bug, no race broadcast on screen), opening-ceremony boat IG live, trail ride 2026,
Footprints in the Sand photo recap (captions + logo cropped).
No NBC/Peacock, Olympic channel/broadcast, Diamond League (Golden Gala wall interview = audio only), RunnerSpace, Flo."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # hook: champ, now 46.47
    "1a": [("arz_final", 50.0, SL), ("footprints_final", 35.0, {}), ("sj_heat", 70.0, BW), ("lonestar26", 52.0, BW)],
    "1b": [("arz_final", 22.0, {}), ("arz_final", 54.0, SL), ("footprints_final", 7.0, {}), ("lonestar26", 62.0, BWS)],
    "1c": [("waymaker", 63.0, {}), ("nightcap", 185.0, {}), ("citius_trials", 31.0, {}), ("usatoday", 6.0, {})],
    # roots
    "2a": [("kshb_family", 4.0, {}), ("kshb_family", 12.0, {}), ("waymaker", 147.0, {})],
    "2b": [("gamecocks19", 14.0, {}), ("gamecocks19", 52.0, {}), ("footprints_final", 21.0, {})],
    "2c": [("gamecocks19", 90.0, BW), ("waymaker", 1158.0, BW)],
    "2d": [("waymaker", 274.0, {}), ("waymaker", 821.0, {}), ("sj_heat", 8.0, {})],
    # 2024: Trials, the farm life, hurt, Noah
    "3a": [("sj_heat", 3.0, {}), ("sj_heat", 72.0, {}), ("sj_heat", 80.0, SL), ("citius_trials", 18.0, {})],
    "3b": [("br_grill", 20.0, {}), ("trailride26", 108.0, {}), ("trailride26", 125.0, SL), ("br_grill", 47.0, {})],
    "3c": [("citius_semi", 22.0, {}), ("citius_semi", 50.0, {})],
    "3d": [("sj_heat", 26.0, BW), ("sj_heat", 76.0, BWS)],
    "3e": [("nightcap", 702.0, {}), ("nightcap", 111.0, {}), ("bodega_boat", 18.0, {})],
    "3f": [("bodega_boat", 22.0, {}), ("sj_heat", 40.0, {}), ("arz_final", 6.0, {})],
    # the final
    "4a": [("arz_final", 2.0, {}), ("arz_final", 26.0, {}), ("arz_final", 50.0, SL), ("arz_final", 57.0, SL)],
    "4b": [("footprints_final", 49.0, {}), ("kshb_family", 30.0, {}), ("footprints_final", 162.0, {}), ("kshb_family", 46.0, {})],
    "4c": [("waymaker", 316.0, {}), ("waymaker", 105.0, {})],
    "4d": [("arz_final", 53.0, BWS), ("footprints_final", 120.0, BW)],
    "4e": [("nightcap", 1959.0, BW), ("footprints_final", 106.0, BW)],
    # money
    "5a": [("waymaker", 526.0, {}), ("waymaker", 189.0, {}), ("footprints_final", 148.0, {})],
    "5b": [("nightcap", 333.0, BW), ("waymaker", 863.0, BW), ("lonestar26", 4.0, BW)],
    "5c": [("nightcap", 2181.0, {}), ("nightcap", 702.0, {}), ("citius_trials", 80.0, {})],
    "5d": [("waymaker", 1074.0, {}), ("trailride26", 40.0, {})],
    # the vanishing
    "6a": [("lonestar26", 14.0, BW), ("lonestar26", 43.0, BWS)],
    "6b": [("citius_semi", 122.0, {}), ("sj_heat", 82.0, SL)],
    "6c": [("arz_final", 58.0, BWS), ("footprints_final", 78.0, BW)],
    "6d": [("lonestar26", 23.0, BW), ("sj_heat", 14.0, BW), ("waymaker", 905.0, BW)],
    "6e": [("lonestar26", 33.0, BW), ("sj_heat", 19.0, BW), ("citius_trials", 141.0, BW)],
    "6f": [("arz_final", 30.0, BWS), ("lonestar26", 71.0, BW)],
    # trains alone, comfortable
    "7a": [("waymaker", 232.0, {}), ("waymaker", 442.0, {}), ("sj_heat", 2.0, BW)],
    "7b": [("sj_heat", 30.0, BWS), ("waymaker", 737.0, BW), ("lonestar26", 90.0, BW)],
    "7c": [("waymaker", 611.0, {}), ("waymaker", 947.0, {})],
    "7d": [("trailride26", 29.0, {}), ("trailride26", 108.0, SL), ("br_grill", 47.0, {}), ("trailride26", 188.0, {}), ("waymaker", 1200.0, {})],
    # 2026
    "8a": [("lonestar26", 4.8, BW), ("lonestar26", 33.0, BW)],
    "8b": [("lonestar26", 43.0, {}), ("lonestar26", 52.0, {}), ("lonestar26", 62.0, SL), ("lonestar26", 81.0, {})],
    "8c": [("lonestar26", 90.6, BW), ("lonestar26", 100.0, {})],
    "8d": [("sj_heat", 3.0, BW), ("sj_heat", 68.0, BWS)],
    "8e": [("gamecocks19", 33.0, BW), ("sj_heat", 79.0, BWS), ("arz_final", 58.0, BW)],
    "8f": [("nightcap", 702.0, BW), ("lonestar26", 62.0, BWS)],
    # close
    "9a": [("trailride26", 30.0, {}), ("trailride26", 6.0, {})],
    "9b": [("gamecocks19", 52.0, {}), ("waymaker", 63.0, {}), ("arz_final", 54.0, SL), ("footprints_final", 7.0, {})],
    "9c": [("arz_final", 53.0, BWS), ("waymaker", 821.0, BW), ("trailride26", 125.0, BW), ("lonestar26", 62.0, BW)],
    "9d": [("sj_heat", 80.0, BW), ("lonestar26", 52.0, BW), ("footprints_final", 162.0, BWS)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 14.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"arz_final": "fan video, Paris 2024", "sj_heat": "Seth Jenny Athletics", "lonestar26": "fan video, 2026",
          "citius_trials": "CITIUS MAG", "citius_semi": "CITIUS MAG", "gamecocks19": "GamecocksOnline", "waymaker": "Waymaker",
          "nightcap": "Nightcap", "br_grill": "Bleacher Report", "usatoday": "USA TODAY", "kshb_family": "KSHB 41",
          "bodega_boat": "Instagram Live", "trailride26": "YouTube vlog", "footprints_final": "Footprints in the Sand",
          "insidelane_rome": "The Inside Lane"}
# banned seconds: end cards, subscribe overlays, Olympic-diving insert in br_grill, results/WR board, live captions
BANNED_B = {"trailride26": [(0, 4), (15, 24), (195, 999)], "br_grill": [(25, 33)], "footprints_final": [(85, 100), (155, 158), (165, 999)],
            "waymaker": [(0, 40)], "lonestar26": [(105, 999)]}
CROPS_B = {"footprints_final": "crop=iw*0.82:ih*0.74:iw*0.04:ih*0.10", "usatoday": "crop=1080:608:0:110",
           "nightcap": "crop=iw*0.5:ih*0.9:iw*0.5:ih*0.06", "gamecocks19": "crop=iw*0.8:ih*0.8:iw*0.1:ih*0.04"}
LAND_B = {"usatoday"}
