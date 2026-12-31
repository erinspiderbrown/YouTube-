"""B-roll beats per VO part for Trackflation (Dec 2026). Identity THE INDEX (tf_kinds.py).
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
Race footage is fan-shot or independent (UIL state fan video, Arcadia stream, fan videos of Quincy/Tate/Jane, YEA Sports AAU).
No NBC/Peacock, Olympic, Worlds, Diamond League, NCAA, RunnerSpace or Flo footage."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # hook: the numbers
    "1a": [("ryun_hs_mile", 236.0, {}), ("ryun_hs_mile", 244.0, SL), ("arcadia_3200_hd", 205.0, {}), ("arcadia_3200_hd", 300.0, {})],
    "1b": [("arcadia_3200_hd", 520.0, {}), ("arcadia_3200_hd", 745.0, {})],
    "1c": [("cleo_supershoe", 35.0, {}), ("uil_6a_state_2025", 470.0, {}), ("uil_6a_state_2025", 46.0, {})],
    "1c2": [("uil_6a_state_2025", 290.0, SL), ("arcadia_3200_hd", 120.0, {})],
    "1d": [("hodge_phiri", 400.0, {}), ("quincy_4466_fan", 30.0, {}), ("vice_swole", 25.0, BWS), ("asinga_fos", 245.0, {})],
    # the proof
    "2a": [("uil_6a_state_2025", 15.0, {}), ("uil_6a_state_2025", 533.0, {}), ("uil_6a_state_2025", 746.0, {})],
    "2b": [("uil_6a_state_2025", 350.0, {}), ("uil_6a_state_2025", 593.0, {}), ("uil_6a_state_2025", 928.0, {})],
    "2c": [("arcadia_3200_hd", 600.0, {}), ("uil_6a_state_2025", 1050.0, {}), ("uil_6a_state_2025", 107.0, {})],
    "2d": [("quincy_4410_runnnsphere", 60.0, {}), ("quincy_4466_fan", 60.0, SL), ("tate_992_fan", 2.0, {}), ("hedengren_423", 8.0, {})],
    "2e": [("uil_6a_state_2025", 441.0, {}), ("ryun_hs_mile", 248.0, BWS), ("arcadia_3200_hd", 400.0, {})],
    # the spikes
    "3a": [("spikes_20_vs_200", 1.0, {})],
    "3b": [("cleo_supershoe", 390.0, {}), ("cleo_supershoe", 420.0, {}), ("spikes_20_vs_200", 7.0, {})],
    "3c": [("cleo_supershoe", 531.0, {}), ("cleo_supershoe", 450.0, {})],
    "3d": [("uil_6a_state_2025", 1111.0, SL), ("arcadia_3200_hd", 650.0, {})],
    "3e": [("cleo_supershoe", 649.0, {}), ("old_vs_super_spikes", 40.0, {})],
    "3f": [("uil_6a_state_2025", 685.0, {}), ("asinga_2048_citius", 200.0, {})],
    "3g": [("uil_6a_state_2025", 989.0, {}), ("uil_6a_state_2025", 776.0, {}), ("uil_6a_state_2025", 1172.0, {})],
    # the kids
    "4a": [("hodge_phiri", 315.0, {})],
    "4b": [("hodge_phiri", 525.0, {}), ("hodge_phiri", 712.0, {}), ("knighton_yea16", 41.0, {})],
    "4c": [("knighton_yea16", 17.0, {}), ("knighton_yea16", 55.0, {})],
    "4c2": [("hodge_phiri", 409.0, SL), ("uil_6a_state_2025", 867.0, {})],
    "4d": [("hodge_phiri", 58.0, BW), ("hodge_phiri", 82.0, BW), ("hodge_phiri", 245.0, BW)],
    "4e": [("cain_nyt", 47.0, {}), ("cain_nyt", 121.0, BW), ("cain_nyt", 173.0, BWS), ("cain_nyt", 383.0, {})],
    # the money
    "5b": [("quincy_wjla", 300.0, {}), ("quincy_4466_fan", 75.0, {}), ("quincy_semi_fan", 40.0, {}), ("tate_992_fan", 6.0, {})],
    "5c": [("hedengren_423", 20.0, {}), ("quincy_semi_fan", 90.0, {}), ("uil_6a_state_2025", 593.0, {})],
    "5d": [("quincy_semi_fan", 100.0, SL)],
    "5e": [("uil_6a_state_2025", 107.0, BW), ("uil_6a_state_2025", 1141.0, {}), ("uil_6a_state_2025", 198.0, SL)],
    # the quiet part
    "6a": [("vice_swole", 436.0, dict(lb=1, slow=0.5))],
    "6b": [("asinga_2048_citius", 230.0, {}), ("asinga_2048_citius", 260.0, {}), ("asinga_fos", 97.0, {})],
    "6c": [("asinga_fos", 108.0, {}), ("asinga_fos", 188.0, {}), ("asinga_2048_citius", 290.0, SL)],
    "6d": [("asinga_fos", 211.0, {}), ("asinga_fos", 290.0, {}), ("asinga_fos", 427.0, {})],
    "6d2": [("hodge_phiri", 105.0, {}), ("hodge_phiri", 198.0, {}), ("asinga_fos", 347.0, {})],
    "6d3": [("hodge_phiri", 152.0, {}), ("hodge_phiri", 362.0, {})],
    "6d4": [("hodge_phiri", 12.0, {}), ("hodge_phiri", 269.0, {}), ("hodge_phiri", 432.0, BW), ("hodge_phiri", 806.0, BWS)],
    "6e": [("knighton_yea16", 70.0, {}), ("knighton_yea16", 181.0, SL), ("knighton_yea16", 123.0, {})],
    "6f": [("knighton_citius", 20.0, {}), ("knighton_citius", 90.0, BW), ("knighton_citius", 160.0, BWS)],
    "6g": [("vice_swole", 163.0, BW), ("vice_swole", 25.0, dict(bw=1, slow=0.5)), ("uil_6a_state_2025", 1202.0, BW), ("vice_swole", 214.0, {})],
    "6h": [("uil_6a_state_2025", 898.0, {}), ("vice_swole", 436.0, dict(slow=0.45)), ("vice_swole", 197.0, BW)],
    "6h2": [("vice_swole", 351.0, {}), ("vice_swole", 9.0, {})],
    "6h3": [("vice_swole", 43.0, {}), ("vice_swole", 385.0, BW)],
    "6i": [("vice_swole", 180.0, BW), ("vice_swole", 25.0, dict(lb=1, slow=0.45))],
    "6j": [("vice_swole", 488.0, {}), ("vice_swole", 625.0, {}), ("vice_swole", 282.0, {})],
    # nobody's testing
    "7a": [("uil_6a_state_2025", 137.0, SL)],
    "7b": [("uil_6a_state_2025", 76.0, {}), ("uil_6a_state_2025", 259.0, {}), ("uil_6a_state_2025", 624.0, {})],
    "7c": [("uil_6a_state_2025", 320.0, {}), ("uil_6a_state_2025", 1080.0, {})],
    "7c2": [("arcadia_3200_hd", 770.0, {}), ("uil_6a_state_2025", 654.0, {})],
    "7d": [("uil_6a_state_2025", 806.0, SL)],
    "7e": [("uil_6a_state_2025", 959.0, {}), ("uil_6a_state_2025", 1019.0, {})],
    # close
    "8a": [("quincy_4466_fan", 20.0, {}), ("tate_992_fan", 4.0, {}), ("hedengren_423", 14.0, {})],
    "8b": [("cleo_supershoe", 420.0, {}), ("quincy_wjla", 400.0, {}), ("uil_6a_state_2025", 441.0, {})],
    "8c": [("arcadia_3200_hd", 700.0, SL), ("uil_6a_state_2025", 228.0, {}), ("uil_6a_state_2025", 167.0, SL)],
    "8d": [("uil_6a_state_2025", 1202.0, {}), ("arcadia_3200_hd", 745.0, {}), ("uil_6a_state_2025", 380.0, SL)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 14.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"ryun_hs_mile": "TV call · 1965 Compton Invitational", "arcadia_3200_hd": "Arcadia Invitational stream", "uil_6a_state_2025": "fan video · Texas state meet",
          "cleo_supershoe": "YouTube · super spikes explainer", "spikes_20_vs_200": "YouTube", "old_vs_super_spikes": "YouTube",
          "quincy_4410_runnnsphere": "runnnsphere", "quincy_4466_fan": "fan video", "quincy_semi_fan": "fan video", "quincy_heckle_nbno": "fan video",
          "quincy_wjla": "ABC7 WJLA", "tate_992_fan": "fan video", "hedengren_423": "fan video", "joelee_pressure": "interview",
          "hodge_phiri": "TRACK All-Access", "hodge_citius": "CITIUS Mag", "asinga_2048_citius": "CITIUS Mag", "asinga_fos": "YouTube",
          "knighton_yea16": "YEA Sports", "knighton_citius": "CITIUS Mag", "knighton_letsrun": "LetsRun", "cain_nyt": "The New York Times",
          "vice_swole": "VICE Sports", "powell_podcast": "podcast", "kitchen_running_effect": "The Running Effect"}
# banned seconds: graphic insert in the Arcadia stream; Olympic podium + swim footage in the shoe explainer; YEA intro/outro and
# football; VICE name lower-thirds and credits; the news ticker inside the NYT film; the host on camera in asinga_fos
BANNED_B = {"arcadia_3200_hd": [(145, 152)], "cleo_supershoe": [(170, 235)], "knighton_yea16": [(0, 6), (134, 151), (187, 999)],
            "vice_swole": [(92, 102), (262, 275), (570, 582), (655, 999)], "cain_nyt": [(0, 22), (295, 315)]}
CROPS_B = {"ryun_hs_mile": "crop=256:192:2:0", "hodge_phiri": "crop=iw:ih*0.80:0:0", "asinga_2048_citius": "crop=1300:731:520:116","knighton_yea16": "crop=iw:ih*0.86:0:0"}
LAND_B = set()
