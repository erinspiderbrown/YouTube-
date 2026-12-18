"""B-roll beats per VO part for "Is Athlos Exploiting Women's Track?" (scratchpad ath/all/BROLL.md + gb/all/BROLL.md).
Each part lists shots (src, source second, options); they are spaced evenly over the part (cuts every ~2.5-5 s).
B-roll audio is muted. Banned: NBC/Olympic/DL/Worlds/NCAA/Flo/RunnerSpace (see BANNED_B: Weltklasse photo in finalleg 9:00,
Worlds/DL inserts in Sprint Culture + CBC + Coach Rob, Olympic photos in CBS)."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); BL = dict(blur=1); BLW = dict(blur=1, bw=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    "1a": [("ohanian_scripps", 30.0, {}), ("ldn_serena_fam", 0.5, {}), ("ohanian_scripps", 70.0, {}), ("athlos_league_promo", 8.0, {})],
    "1b1": [("athlos_fan", 75.0, BW), ("finalleg_cancel", 62.0, BW), ("ldn_trp_mile", 95.0, {})],
    "1c": [("gst_hocker_philly", 288.0, {}), ("ts_lj_round1", 10.0, {}), ("athlos_fan", 330.0, {}), ("ohanian_time", 40.0, {})],
    "1d": [("ohanian_billion", 30.0, {}), ("athlos_keys", 285.0, SL), ("ohanian_scripps", 100.0, BW)],
    "2a": [("ohanian_time", 80.0, {}), ("ohanian_billion", 100.0, {}), ("ohanian_billion", 150.0, {}), ("ohanian_time", 150.0, {})],
    "2b": [("athlos_ts", 8.0, {}), ("athlos_fan", 318.0, {}), ("athlos60k", 5.0, {})],
    "2c": [("athlos60k", 25.0, {}), ("kipyegon_60k", 20.0, {}), ("athlos_keys", 380.0, {})],
    "2d": [("ohanian_billion", 200.0, {})],
    "2e": [("ohanian_shacarri_miami", 2.0, {}), ("ohanian_billion", 60.0, {}), ("ohanian_time", 250.0, {})],
    "2f": [("ohanian_billion", 210.0, BW), ("athlos_fan", 420.0, {}), ("ohanian_time", 330.0, BW)],
    "3a": [("gst_hocker_philly", 15.0, {}), ("mj28", 1.0, {}), ("gst_fan_philly", 370.0, {}), ("gst_hocker_philly", 35.0, {})],
    "3b": [("ohanian_cbs_tara", 30.0, {}), ("athlos_fan", 228.0, {})],
    "3c1": [("ts_lj_round1", 25.0, {}), ("ts_billboards", 1.0, {}), ("ts_lj_round1", 50.0, {})],
    "3d": [("ts_lj_round1", 65.0, SL), ("ldn_trp_400", 25.0, {}), ("ldn_trp_mile", 160.0, {}), ("ohanian_scripps", 58.0, {})],
    "3e": [("ldn_trp_400", 140.0, {}), ("ldn_trp_100", 260.0, {}), ("ldn_fan_short", 1.0, {}), ("athlos_keys", 95.0, {})],
    "3f": [("mj28", 22.0, BW), ("ohanian_time", 350.0, {})],
    "4a": [("athlos_league_promo", 25.0, {}), ("athlos_league_promo", 33.0, {}), ("athlos_league_promo", 40.0, {})],
    "4b": [("ohanian_scripps", 88.0, {}), ("athlos_league_promo", 1.0, BW)],
    "4c": [("coachrob_bigger_plan", 2.0, {}), ("ldn_trp_mile", 5.0, {}), ("ldn_trp_mile", 40.0, {})],
    "4d": [("athlos_league_promo", 15.0, BWS), ("jcq_citius", 30.0, BW)],
    "5a": [("cbc_cancel", 1145.0, {}), ("jcq_citius", 60.0, BW), ("finalleg_cancel", 0.5, {})],
    "5b": [("finalleg_cancel", 64.0, {}), ("finalleg_cancel", 70.0, {}), ("jcq_citius", 150.0, BW)],
    "5c": [("coachrob_cancel", 20.0, BW), ("athlos_keys", 285.0, BW), ("athlos_fan", 75.0, BW)],
    "5d": [("athlos_ts", 40.0, BL), ("finalleg_cancel", 600.0, {}), ("jcq_citius", 200.0, BW)],
    "5e": [("jcq_citius", 300.0, BW), ("mj28", 50.0, BW), ("ohanian_scripps", 190.0, BW)],
    "6a": [("ldn_trp_mile", 170.0, {}), ("ldn_trp_100", 90.0, {})],
    "6b": [("ldn_trp_mile", 172.0, SL), ("ldn_trp_100", 110.0, {}), ("ldn_trp_mile", 92.0, {})],
    "6c": [("ldn_trp_100", 270.0, {}), ("ldn_trp_100", 300.0, SL)],
    "6d": [("ldn_trp_400", 25.0, {}), ("ldn_trp_mile", 10.0, {}), ("ldn_trp_mile", 60.0, {})],
    "7a": [("athlos_fan", 335.0, {}), ("ohanian_scripps", 75.0, {}), ("athlos_keys", 95.0, {})],
    "7b": [("ldn_trp_mile", 175.0, {}), ("ldn_trp_100", 120.0, {}), ("ldn_trp_400", 150.0, {})],
    "7c": [("athlos_fan", 345.0, BL), ("ldn_trp_100", 280.0, BL), ("ldn_trp_400", 210.0, BL)],
    "7d": [("ldn_trp_mile", 20.0, BL), ("athlos_fan", 440.0, BL)],
    "7e": [("ohanian_scripps", 190.0, BW), ("ohanian_time", 380.0, BW), ("ldn_trp_mile", 172.0, BW)],
    "8a": [("athlos_league_promo", 18.0, BW), ("ts_lj_round1", 30.0, BW), ("finalleg_cancel", 63.0, BW), ("ldn_trp_mile", 172.0, BW), ("athlos_fan", 340.0, BW)],
    "8b": [("gst_fan_philly", 600.0, BW), ("ohanian_time", 20.0, {}), ("ohanian_cbs_safp", 120.0, {})],
    "8c": [("ohanian_billion", 130.0, {}), ("ohanian_scripps", 220.0, {}), ("ohanian_time", 120.0, {}), ("athlos_fan", 420.0, BW)],
    "8d": [("ldn_trp_400", 210.0, SL), ("ts_lj_round1", 70.0, SL), ("ldn_fan_short", 5.0, SL), ("athlos_keys", 380.0, BWS)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 12.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"athlos_fan": "Elisa and Levi · Athlos 2025", "athlos_keys": "Shanteona Keys · Athlos 2025", "athlos_ts": "Henry Paul · Times Square",
          "athlos60k": "via Bodega Track · Athlos NYC", "gst_hocker_philly": "Cole Hocker · YouTube", "gst_fan_philly": "fan video · Philadelphia 2025",
          "mj28": "The Telegraph", "ohanian_scripps": "Scripps Sports", "ohanian_billion": "Front Office Sports", "ohanian_time": "TIME",
          "ohanian_cbs_tara": "CBS Mornings", "ohanian_cbs_safp": "CBS Mornings", "ohanian_shacarri_miami": "ATHLOS", "ohanian_ldn": "ATHLOS",
          "athlos_league_promo": "ATHLOS", "ts_lj_round1": "ATHLOS · Times Square", "ts_billboards": "ATHLOS", "ldn_serena_fam": "DeNeva Wilson",
          "ldn_fan_short": "Rosemina_jr", "ldn_trp_100": "Total Running Productions", "ldn_trp_400": "Total Running Productions",
          "ldn_trp_mile": "Total Running Productions", "finalleg_cancel": "The Final Leg", "cbc_cancel": "CBC Sports", "jcq_citius": "CITIUS MAG",
          "coachrob_cancel": "Coach Rob", "coachrob_bigger_plan": "Coach Rob", "kipyegon_60k": "CITIUS MAG", "citius_expands": "CITIUS MAG"}
BANNED_B = {"athlos_fan": [(0, 60), (90, 180), (265, 305), (385, 405), (465, 490)], "athlos_keys": [(0, 90), (165, 240), (300, 360)],
            "athlos_ts": [(17, 25), (28, 36), (44, 46)], "gst_fan_philly": [(0, 345), (400, 412), (490, 500), (550, 560), (670, 680), (760, 9999)],
            "gst_hocker_philly": [(655, 668)], "finalleg_cancel": [(535, 565)], "ohanian_cbs_tara": [(155, 165), (305, 350)],
            "ohanian_cbs_safp": [(0, 48), (95, 105)], "cbc_cancel": [(55, 70), (115, 130), (355, 370), (715, 735), (1675, 1700), (1795, 1815), (2035, 2060), (2275, 2370), (2455, 2475)],
            "ldn_trp_100": [(480, 9999)], "ldn_trp_400": [(395, 9999)], "ldn_trp_mile": [(605, 9999)], "coachrob_league": [(240, 300)],
            "tevin_missing": [(0, 9999)], "ohanian_billion": [(0, 2)]}
CROPS_B = {}
LAND_B = set()
