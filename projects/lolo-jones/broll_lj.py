"""B-roll beats per VO part for the Lolo Jones video (Dec 2026). Identity FLASHBULB vs SCOREBOARD (lj_kinds.py).
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
No NBC/Peacock (the 2008 final re-upload is NBC-bugged: never used), no Olympic broadcast, no Worlds/DL/NCAA/Flo/RunnerSpace.
Race footage = fan video from the stands at the 2024 trials (stadium screens that carry the broadcast feed are banned).
Photos (ph_*) are Wikimedia Commons stills turned into depth-pull clips (tools/depth_still.py); credits in the description."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # 1 hook: zero medals, all the hype
    "1a": [("ph_p40", 0.0, {}), ("lolo_trials24_semi", 40.0, SL), ("ph_p38", 0.0, BW)],
    "1b": [("ph_p27", 0.0, {}), ("lolo_tamron", 130.0, {})],
    "1c": [("lolo_hbo_virgin", 20.0, {}), ("ph_p26", 0.0, {}), ("lolo_et_meangirl", 12.0, {})],
    "1d": [("lolo_citius_2024", 40.0, {}), ("ph_p29", 0.0, SL)],
    # 2 the come-up and 2008
    "2a": [("ph_p40", 2.0, BW), ("lolo_nightline", 290.0, {}), ("ph_p31", 0.0, BW)],
    "2b": [("ph_p42", 0.0, {}), ("ph_p40", 1.0, {})],
    "2c": [("ph_p38", 0.0, {}), ("lolo_ap_2008", 2.0, {})],
    "2d": [("lolo_ap_2008", 8.0, SL), ("ph_p00", 0.0, SL)],
    "2e": [("lolo_ap_2008", 18.0, BWS), ("ph_p38", 2.0, BW)],
    "2f": [("lolo_letsrun_2012", 30.0, {}), ("ph_p27", 2.0, {})],
    # 3 the sponsors / media darling
    "3a": [("lolo_letsrun_2012", 150.0, BW), ("ph_p26", 1.0, {})],
    "3b": [("ph_p23", 0.0, {}), ("ph_p30", 0.0, {}), ("ph_p32", 0.0, {})],
    "3c": [("lolo_hbo_virgin", 40.0, {}), ("lolo_tamron", 380.0, {})],
    "3d": [("lolo_hbo_virgin", 100.0, {}), ("ph_p33", 0.0, SL)],
    # 4 London 2012
    "4a": [("lolo_lsu_press2012", 20.0, {}), ("lolo_lsu_press2012", 90.0, SL)],
    "4b": [("ph_p27", 0.0, {}), ("ph_p23", 2.0, {}), ("lolo_amdg_2012", 20.0, {})],
    "4c": [("lolo_cnn_critics", 10.0, {}), ("lolo_cnn_nyt", 14.0, {})],
    "4d": [("lolo_cnn_critics", 40.0, {}), ("ph_p26", 2.0, BW)],
    "4e": [("ph_p35", 0.0, {}), ("ph_p34", 0.0, BW)],
    "4f": [("lolo_letsrun_2012", 200.0, {}), ("lolo_kcci_teammates", 10.0, {})],
    "4g": [("lolo_letsrun_2012", 250.0, SL), ("lolo_letsrun_2012", 300.0, {})],
    "4h": [("lolo_amdg_2012", 120.0, {})],
    "4i": [("lolo_amdg_2012", 270.0, {}), ("ph_p23", 3.0, BW)],
    # 5 bobsled
    "5a": [("ph_p28", 0.0, {}), ("ph_p24", 0.0, {})],
    "5b": [("ph_p25", 0.0, {}), ("ph_p03", 0.0, SL), ("ph_p13", 0.0, {})],
    "5c": [("ph_p14", 0.0, BW), ("ph_p15", 0.0, {})],
    "5d": [("ph_p02", 0.0, {}), ("ph_p16", 0.0, SL), ("ph_p28", 2.0, BW)],
    "5e": [("ph_p17", 0.0, BWS), ("ph_p24", 2.0, BW)],
    # 6 TV more than track
    "6a": [("lolo_lol_bobsled", 50.0, {}), ("lolo_et_meangirl", 18.0, {})],
    "6b": [("lolo_nightline", 300.0, {}), ("lolo_nightline", 505.0, {})],
    "6c": [("lolo_tamron", 200.0, {}), ("lolo_fos_fireside", 400.0, {})],
    "6d": [("ph_p05", 0.0, {}), ("ph_p08", 0.0, SL), ("ph_p10", 0.0, {})],
    "6e": [("ph_p11", 0.0, {}), ("ph_p20", 0.0, BW), ("ph_p21", 0.0, {})],
    # 7 2024 trials at 41
    "7a": [("lolo_trials24_heat", 20.0, {}), ("lolo_trials24_heat", 30.0, SL)],
    "7b": [("lolo_trials24_heat", 38.0, {}), ("lolo_trials24_heat", 48.0, SL), ("lolo_trials24_heat", 58.0, {})],
    "7c": [("lolo_trials24_semi", 24.0, {}), ("lolo_trials24_semi", 46.0, SL)],
    "7d": [("lolo_citius_2024", 260.0, {}), ("lolo_citius_2024", 300.0, {})],
    "7e": [("lolo_trials24_semi", 52.0, BWS)],
    # 8 verdict
    "8a": [("ph_p30", 2.0, {}), ("ph_p00", 2.0, {}), ("ph_p42", 2.0, {})],
    "8b": [("lolo_letsrun_2012", 60.0, {}), ("ph_p26", 3.0, BW)],
    "8c": [("lolo_letsrun_2012", 100.0, SL), ("ph_p38", 3.0, BW)],
    "8d": [("ph_p40", 3.0, BW), ("lolo_tamron", 600.0, BW)],
    "8e": [("ph_p29", 2.0, BWS)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 12.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"lolo_ap_2008": "AP", "lolo_amdg_2012": "ESPN · phone video", "lolo_citius_2024": "CITIUS MAG", "lolo_cnn_critics": "HLN / CNN",
          "lolo_cnn_nyt": "CNN", "lolo_et_meangirl": "Entertainment Tonight", "lolo_hbo_virgin": "HBO Real Sports", "lolo_kcci_teammates": "KCCI 8 News",
          "lolo_letsrun_2012": "LetsRun.com", "lolo_lol_bobsled": "LOL Network · Old Spice", "lolo_lsu_press2012": "press conference · 2012",
          "lolo_nightline": "ABC Nightline", "lolo_tamron": "Tamron Hall Show", "lolo_trials24_heat": "fan video · 2024 trials",
          "lolo_trials24_semi": "fan video · 2024 trials", "lolo_fos_fireside": "fireside chat", "lolo_afr_2026": "AFR podcast", "lolo_cvv": "Insight podcast"}
# banned seconds: stadium screens carrying the broadcast feed (trials), NBC Olympic inserts in the ESPN phone video,
# the opening race footage in Nightline, end cards
BANNED_B = {"lolo_trials24_heat": [(0, 17), (70, 9999)], "lolo_trials24_semi": [(0, 22), (68, 9999)],
            "lolo_amdg_2012": [(78, 92), (160, 178), (243, 257)], "lolo_nightline": [(0, 31)],
            "lolo_et_meangirl": [(80, 9999)], "lolo_hbo_virgin": [(0, 8), (138, 9999)], "lolo_lol_bobsled": [(0, 44), (82, 9999)],
            "lolo_2008final_reup": [(0, 9999)]}
CROPS_B = {}
LAND_B = set()
