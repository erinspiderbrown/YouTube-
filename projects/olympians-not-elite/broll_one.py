"""v2 (harsher redo, 18 Dec 2026). B-roll beats per VO part for "Most Olympians aren't elite" (Dec 2026).
Each part lists shots (src, source second, options), spread evenly over the part. B-roll audio is muted.
No NBC/Olympic broadcast/DL/Worlds/NCAA/Flo/RunnerSpace. Paris race pictures only as agency stills inside the WION package
(cropped, no broadcast bug) and AkaNumbers' own results tables; the race moments are rebuilt as our own heat-sheet graphics.
Fan-shot Athlos stands footage (Total Running Productions) and athlete vlogs stand in for generic race B-roll."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); BL = dict(blur=1); BLW = dict(blur=1, bw=1); SLW = dict(slow=0.6, bw=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    "1a": [("ldn_trp_400", 25.0, {}), ("tx4x4", 30.0, {}), ("ldn_trp_100", 270.0, SL), ("tx4x4", 120.0, {})],
    "1b": [("cwg4x1", 160.0, {}), ("tattoo_reu", 1.0, {}), ("cwg4x1", 400.0, {}), ("tattoo_reu", 31.0, {})],
    "1c": [("tattoo_usat", 16.0, {}), ("ldn_trp_100", 95.0, BW), ("tattoo_reu", 3.0, {}), ("gst_fan_philly", 395.0, BW), ("ldn_trp_mile", 190.0, BWS)],
    "2a": [("reuters", 100.0, {})],
    "2ab": [("money_count", 2.0, BW), ("wion", 30.0, {})],
    "2b": [("reuters", 41.0, {}), ("wion", 38.0, BW), ("money_count2", 0.0, {})],
    "2c": [("money_count", 4.0, {})],
    "2cb": [("bi", 254.0, {}), ("reuters", 104.0, {})],
    "2d": [("money_count2", 3.0, {}), ("ldn_trp_100", 300.0, {}), ("bi", 218.6, BW)],
    "3a": [("ldn_trp_100", 275.0, SL), ("akanumbers", 22.0, {}), ("gst_fan_philly", 372.0, {})],
    "3b": [("akanumbers", 32.0, {}), ("ldn_trp_400", 160.0, {})],
    "3c": [("akanumbers", 45.0, {}), ("fivek", 240.0, {}), ("somali", 12.0, {})],
    "3d": [("ldn_trp_400", 140.0, BW), ("tattoo_reu", 33.0, BW), ("ldn_trp_mile", 165.0, BWS)],
    "4a": [("akanumbers", 15.0, {}), ("ldn_trp_100", 280.0, SL), ("akanumbers", 60.0, {})],
    "4b": [("wion", 26.0, {}), ("tate_state", 300.0, {}), ("wion", 42.0, SL)],
    "4c": [("wion", 24.0, {}), ("firisua_abc", 101.0, {}), ("firisua_abc", 104.0, SL)],
    "5a": [("cwg4x1", 0.5, {}), ("cwg4x1", 4.0, SL), ("azz_pod", 300.0, {}), ("cwg4x1", 165.0, {})],
    "5b": [("aus_final", 8.0, {}), ("aus_final", 14.0, SL), ("azz_pod", 1250.0, {}), ("azz2019", 4.0, {}), ("tate_state", 610.0, {})],
    "5c": [("bond_ht", 3.0, {}), ("bond_ht", 9.0, SL), ("bond_sf", 4.0, {}), ("aus_final", 20.0, {})],
    "5d": [("cwg4x1", 350.0, {}), ("cwg4x1", 405.0, SL), ("cwg4x1", 160.0, BW)],
    "6a": [("ldn_trp_400", 210.0, {}), ("ldn_trp_400", 30.0, SL)],
    "6b": [("tx4x4", 60.0, {}), ("tx4x4", 150.0, {}), ("ldn_trp_400", 35.0, {})],
    "6c": [("ldn_trp_400", 220.0, SL), ("tx4x4", 200.0, BW)],
    "6d": [("tate_state", 900.0, {}), ("tx4x4", 250.0, {}), ("tx4x4", 290.0, SL)],
    "6e": [("tattoo_usat", 47.0, {}), ("tattoo_reu", 28.0, {}), ("ldn_trp_400", 140.0, BWS)],
    "7a": [("jam200_tv", 1.0, {}), ("jam200_tv", 15.0, {}), ("jam200_fan", 9.0, {}), ("jam200_tv", 50.0, SL)],
    "7b": [("jam200_fan", 18.0, SL), ("jam200_tv", 58.0, {})],
    "7c": [("jam200_tv", 75.0, {}), ("jam200_tv", 82.0, BW), ("cwg4x1", 260.0, BW)],
    "7d": [("akanumbers", 28.0, {}), ("gst_fan_philly", 372.0, SL), ("jam200_fan", 22.0, BW)],
    "8a": [("ldn_trp_mile", 95.0, {}), ("somali", 30.0, {})],
    "8b": [("ldn_trp_mile", 172.0, {})],
    "8bb": [("tate_state", 1000.0, {}), ("ldn_trp_mile", 192.0, SL)],
    "8c": [("fivek", 262.0, {}), ("fivek", 285.0, SL), ("nielsen", 840.0, {})],
    "8d": [("fivek", 300.0, BW), ("ldn_trp_mile", 165.0, BWS)],
    "9a0": [("ts_lj_round1", 0.5, {}), ("tate_state", 1180.0, {})],
    "9a1": [("ts_lj_round1", 20.0, SL), ("ts_lj_round1", 40.0, {})],
    "9a2": [("ts_lj_round1", 60.0, BW), ("tate_state", 1120.0, BW)],
    "9a3": [("ts_lj_round1", 70.0, {}), ("tate_state", 1160.0, SL)],
    "9a": [("ts_lj_round1", 10.0, {}), ("ts_lj_round1", 30.0, SL), ("tate_state", 1150.0, {})],
    "9b": [("ts_lj_round1", 50.0, {}), ("tate_state", 1100.0, SL)],
    "9c": [("tate_state", 610.0, {}), ("tx4x4", 300.0, SL)],
    "9d": [("gst_fan_philly", 420.0, {}), ("gst_fan_philly", 460.0, SL)],
    "10a": [("money_count", 2.0, BW), ("akanumbers", 55.0, {}), ("ldn_trp_400", 35.0, BW)],
    "10b": [("wion", 34.0, BW), ("tattoo_reu", 20.0, BW), ("firisua_abc", 14.0, BW)],
    "10c": [("ldn_trp_100", 300.0, {}), ("tattoo_reu", 10.0, BW), ("ldn_trp_400", 100.0, SL)],
    "10c2": [("money_count", 6.0, {}), ("reuters", 20.0, {}), ("ldn_trp_100", 330.0, SL)],
    "10d": [("tattoo_usat", 16.0, BW), ("tx4x4", 120.0, SL), ("ldn_trp_100", 272.0, SLW)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 12.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"wion": "WION · photos", "firisua_abc": "ABC International Development", "reuters": "Reuters", "somali": "The Sun",
          "akanumbers": "AkaNumbers · results", "fivek": "the 5k guys", "nielsen": "The Nielsen Twins", "wusa": "WUSA9", "wfaa": "WFAA",
          "bi": "Business Insider", "ostrander": "Allie Ostrander · YouTube", "symmonds": "Nick Symmonds Too · YouTube", "money_count": "StockVid", "money_count2": "Free Render Footage",
          "ldn_trp_100": "Total Running Productions", "ldn_trp_400": "Total Running Productions", "ldn_trp_mile": "Total Running Productions",
          "gst_fan_philly": "fan video · Philadelphia 2025", "ts_lj_round1": "ATHLOS · Times Square",
          "tattoo_usat": "USA TODAY Sports", "tattoo_reu": "Reuters", "cwg4x1": "Glasgow 2026 · RunVolt", "aus_final": "Australian Championships 2026",
          "bond_ht": "Vic Pascoe", "bond_sf": "Vic Pascoe", "azz2019": "Vic Pascoe", "azz_pod": "No Niche Needed podcast",
          "tx4x4": "ATHLETE2M · UIL state 2026", "tate_state": "Stargazing Media · UIL state 2025", "jam200_tv": "Run The Lane",
          "jam200_fan": "SPRINTS FINEST · fan video"}
BANNED_B = {"wion": [(0, 22), (48, 9999)], "reuters": [(0, 4), (84, 96), (116.5, 130)], "somali": [(56, 9999)], "firisua_abc": [(46, 56), (158, 9999)],
            "akanumbers": [(0, 9), (66, 9999)], "wusa": [(19, 9999)],
            "bi": [(28, 121.5), (128, 218), (226, 249.5), (269, 335), (336, 362), (381, 385), (399, 455), (475, 513), (520, 9999)],
            "gst_fan_philly": [(0, 345), (400, 412), (490, 500), (550, 560), (670, 680), (760, 9999)],
            "ldn_trp_100": [(480, 9999)], "ldn_trp_400": [(395, 9999)], "ldn_trp_mile": [(605, 9999)]}
CROPS_B = {"wion": "crop=iw*0.80:ih*0.78:iw*0.10:ih*0.06", "somali": "crop=iw*0.86:ih*0.86:0:ih*0.14",
           "bi": "crop=iw*0.86:ih*0.86:iw*0.07:ih*0.14", "akanumbers": "crop=iw*0.84:ih*0.84:iw*0.08:ih*0.08"}
LAND_B = set()
