"""B-roll beats per VO part for "Most Olympians aren't elite" (Dec 2026).
Each part lists shots (src, source second, options), spread evenly over the part. B-roll audio is muted.
No NBC/Olympic broadcast/DL/Worlds/NCAA/Flo/RunnerSpace. Paris race pictures only as agency stills inside the WION package
(cropped, no broadcast bug) and AkaNumbers' own results tables; the race moments are rebuilt as our own heat-sheet graphics.
Fan-shot Athlos stands footage (Total Running Productions) and athlete vlogs stand in for generic race B-roll."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1); BL = dict(blur=1); BLW = dict(blur=1, bw=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    "1a": [("wion", 24.0, {}), ("wion", 30.0, SL), ("ldn_trp_100", 265.0, {}), ("wion", 38.0, {})],
    "1b": [("firisua_abc", 1.0, {}), ("firisua_abc", 101.0, {}), ("wion", 40.0, {})],
    "1c": [("ldn_trp_100", 95.0, {}), ("reuters", 18.0, {}), ("ldn_trp_mile", 190.0, {}), ("gst_fan_philly", 395.0, {}), ("money_count", 2.0, BW)],
    "2a": [("reuters", 112.0, {}), ("nielsen", 20.0, {})],
    "2b": [("reuters", 41.0, {}), ("nielsen", 106.0, {}), ("ldn_trp_100", 270.0, SL)],
    "2c": [("fivek", 240.0, {}), ("fivek", 262.0, {}), ("akanumbers", 22.0, {}), ("fivek", 285.0, {})],
    "2d": [("somali", 12.0, {}), ("somali", 30.0, {}), ("somali", 40.0, SL)],
    "2e": [("akanumbers", 32.0, {}), ("akanumbers", 45.0, {}), ("reuters", 104.0, {}), ("akanumbers", 55.0, {})],
    "3a": [("ldn_trp_100", 275.0, SL), ("gst_fan_philly", 372.0, {}), ("ldn_trp_100", 300.0, {})],
    "3b": [("akanumbers", 15.0, {}), ("reuters", 108.0, {}), ("akanumbers", 60.0, {})],
    "3c": [("ldn_trp_400", 25.0, {}), ("akanumbers", 28.0, {}), ("ldn_trp_100", 280.0, SL)],
    "3d": [("ldn_trp_400", 140.0, BW), ("ldn_trp_mile", 165.0, BWS)],
    "4a": [("wion", 26.0, {}), ("wion", 42.0, SL), ("firisua_abc", 104.0, {})],
    "4b": [("fivek", 300.0, {}), ("nielsen", 840.0, {}), ("ts_lj_round1", 10.0, {})],
    "4c": [("fivek", 248.0, SL), ("nielsen", 300.0, {})],
    "5a": [("ldn_trp_100", 320.0, SL), ("fivek", 270.0, {}), ("reuters", 42.0, {})],
    "5b": [("firisua_abc", 62.0, {}), ("firisua_abc", 140.0, {}), ("firisua_abc", 150.0, {}), ("firisua_abc", 125.0, {})],
    "5c": [("firisua_abc", 12.0, BW), ("ldn_trp_100", 90.0, BW), ("firisua_abc", 145.0, BWS), ("ldn_trp_mile", 175.0, BW)],
    "6a": [("ts_lj_round1", 30.0, {}), ("ts_lj_round1", 50.0, SL), ("reuters", 114.0, {})],
    "6b": [("nielsen", 35.0, {}), ("nielsen", 310.0, {}), ("fivek", 380.0, BW)],
    "6c": [("fivek", 390.0, BW), ("nielsen", 600.0, BW)],
    "6d": [("reuters", 60.0, {}), ("reuters", 125.0, {}), ("reuters", 20.0, {})],
    "7a": [("wusa", 1.0, {}), ("wusa", 5.0, SL), ("ldn_trp_400", 160.0, {})],
    "7b": [("ldn_trp_100", 120.0, {}), ("ldn_trp_100", 160.0, {}), ("ldn_trp_400", 35.0, {})],
    "7c1": [("ldn_trp_mile", 95.0, {}), ("ldn_trp_100", 110.0, {})],
    "7c2": [("ldn_trp_mile", 192.0, SL)],
    "7d": [("ldn_trp_400", 30.0, {}), ("ldn_trp_100", 340.0, SL)],
    "8a": [("bi", 20.0, {}), ("symmonds", 22.0, {})],
    "8b1": [("wusa", 2.0, {}), ("money_count", 4.0, {}), ("bi", 254.0, {})],
    "8c": [("money_count2", 0.0, {}), ("ldn_trp_100", 268.0, SL), ("wion", 34.0, BW)],
    "8d": [("bi", 222.0, BW), ("fivek", 255.0, BW), ("nielsen", 900.0, BW), ("firisua_abc", 14.0, BW)],
    "8e": [("ldn_trp_100", 300.0, {}), ("ldn_trp_400", 210.0, {}), ("ldn_trp_100", 330.0, SL)],
    "9a": [("firisua_abc", 3.0, SL), ("firisua_abc", 130.0, {})],
    "9b": [("wion", 24.0, BW), ("ldn_trp_100", 272.0, SL), ("reuters", 20.0, {}), ("somali", 20.0, BW)],
    "9c": [("ldn_trp_mile", 190.0, SL), ("ldn_trp_mile", 172.0, BWS)],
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
          "gst_fan_philly": "fan video · Philadelphia 2025", "ts_lj_round1": "ATHLOS · Times Square"}
BANNED_B = {"wion": [(0, 22), (48, 9999)], "reuters": [(0, 4), (84, 96)], "somali": [(56, 9999)], "firisua_abc": [(46, 56), (158, 9999)],
            "akanumbers": [(0, 9), (66, 9999)], "wusa": [(19, 9999)],
            "bi": [(28, 121.5), (128, 218), (226, 249.5), (269, 335), (336, 362), (381, 385), (399, 455), (475, 513), (520, 9999)],
            "gst_fan_philly": [(0, 345), (400, 412), (490, 500), (550, 560), (670, 680), (760, 9999)],
            "ldn_trp_100": [(480, 9999)], "ldn_trp_400": [(395, 9999)], "ldn_trp_mile": [(605, 9999)]}
CROPS_B = {"wion": "crop=iw*0.80:ih*0.78:iw*0.10:ih*0.06", "somali": "crop=iw*0.86:ih*0.86:0:ih*0.14",
           "bi": "crop=iw*0.86:ih*0.86:iw*0.07:ih*0.14", "akanumbers": "crop=iw*0.84:ih*0.84:iw*0.08:ih*0.08"}
LAND_B = set()
