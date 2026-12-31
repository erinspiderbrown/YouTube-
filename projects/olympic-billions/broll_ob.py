"""B-roll beats per VO part for "The Olympics Make Billions. Who Gets the Money?" (Dec 2026). Identity THE VAULT LEDGER.
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
No NBC/Peacock, no Olympic broadcast/Olympics.com, no Worlds/DL/NCAA/Flo/RunnerSpace. Venue/HQ footage comes from
independent drone/vlog channels (KostasGur Athens, Torino bobsleigh vlog, IOC House tour), news packages (CBC Montreal,
Business Insider Rio, AP), CNBC's athlete-money feature (its Worlds race shot at ~245 s is banned) and the race/money
clips reused from the Olympians video (fan-shot meets, UIL state, money counting)."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # 1 the hook: billions vs zero
    "1a": [("money_count", 2.0, SL), ("ldn_trp_100", 270.0, {}), ("money_count2", 1.0, {})],
    "1b": [("ioc_house_gg", 2.0, {}), ("money_count", 6.0, {}), ("ioc_house_gg", 140.0, SL)],
    "1c": [("ldn_trp_400", 25.0, {}), ("tx4x4", 30.0, SL)],
    "1d": [("ioc_house_gg", 320.0, {}), ("athens_drone", 12.0, {}), ("ldn_trp_100", 300.0, BW)],
    # 2 where it comes from
    "2a": [("money_count2", 3.0, {}), ("ldn_trp_100", 95.0, {}), ("money_count", 4.0, BW)],
    "2b": [("ioc_house_gg", 200.0, {}), ("ioc_house_gg", 215.0, SL), ("money_count2", 5.0, {})],
    "2c": [("rio_cnn", 4.0, {}), ("gst_fan_philly", 372.0, {}), ("rio_cnn", 19.0, {})],
    "2d": [("ldn_trp_400", 160.0, {}), ("gst_fan_philly", 395.0, SL), ("money_count", 2.0, BW)],
    # 3 where it goes
    "3a": [("ioc_house_gg", 230.0, {}), ("ioc_house_gg", 250.0, SL)],
    "3b": [("ioc_house_gg", 270.0, {}), ("money_count", 6.0, SL)],
    "3c": [("ioc_house_gg", 2.0, SL)],
    "3d": [("tx4x4", 120.0, {}), ("ldn_trp_400", 210.0, SL)],
    "3e": [("ioc_house_gg", 181.0, {}), ("ioc_house_gg", 330.0, {}), ("ioc_house_gg", 290.0, SL)],
    "3f": [("ioc_house_gg", 340.0, {}), ("money_count2", 2.0, {})],
    "3g": [("ioc_house_gg", 227.0, BW), ("tx4x4", 250.0, {}), ("ldn_trp_mile", 165.0, BWS)],
    # 4 host cities
    "4a": [("athens_drone", 40.0, {}), ("athens_drone", 70.0, SL), ("torino_bwt", 426.0, {})],
    "4b": [("montreal_cbc", 17.6, {}), ("montreal_cbc", 35.0, SL), ("montreal_cbc", 53.0, {})],
    "4c": [("rio_euronews", 9.0, {}), ("rio_euronews", 51.5, {}), ("rio_cnn", 96.0, SL), ("rio_cnn", 70.0, BW)],
    "4d": [("athens_drone", 95.0, {}), ("torino_bwt", 853.0, {}), ("torino_bwt", 995.0, SL)],
    "4e": [("athens_drone", 120.0, {}), ("gst_fan_philly", 420.0, {})],
    "4f": [("ioc_house_gg", 318.0, {}), ("ioc_house_gg", 2.0, SL)],
    # 5 the business
    "5a": [("ldn_trp_100", 275.0, SL), ("ldn_trp_400", 30.0, {}), ("tx4x4", 60.0, {})],
    "5b": [("ldn_trp_mile", 95.0, {}), ("tate_state", 300.0, {}), ("cwg4x1", 160.0, {})],
    "5c": [("ldn_trp_100", 280.0, {}), ("ioc_house_gg", 215.0, {})],
    "5d1": [("athens_drone", 12.0, SL), ("cnbc_athletes_money", 80.0, {})],
    "5d2": [("athens_drone", 40.0, BW)],
    # 6 amateur from the jump
    "6a": [("ioc_house_gg", 46.0, {}), ("ioc_house_gg", 52.0, SL)],
    "6b": [("torino_bwt", 1595.0, {}), ("torino_bwt", 980.0, BW)],
    "6c1": [("ldn_trp_100", 300.0, {}), ("tx4x4", 290.0, {})],
    "6c2": [("ldn_trp_400", 220.0, SL), ("ldn_trp_100", 330.0, BW)],
    "6d": [("tate_state", 610.0, {}), ("tx4x4", 200.0, SL)],
    # 7 the complaints
    "7a": [("cnbc_athletes_money", 10.0, {}), ("cnbc_athletes_money", 760.0, {}), ("money_count", 4.0, BW)],
    "7b1": [("cnbc_athletes_money", 30.0, {}), ("cnbc_athletes_money", 520.0, {})],
    "7b2": [("cnbc_athletes_money", 560.0, {}), ("ldn_trp_400", 140.0, BW)],
    "7c": [("gst_fan_philly", 460.0, {}), ("tate_state", 900.0, {}), ("ldn_trp_100", 95.0, BWS)],
    "7d": [("cnbc_athletes_money", 700.0, {}), ("ldn_trp_400", 35.0, SL)],
    # 8 doping
    "8a": [("retests_ap_45", 5.0, {}), ("retests_ap_45", 30.0, BW)],
    "8b": [("retests_ap_45", 55.0, {}), ("retests_ap_45", 80.0, {}), ("retests_ap_45", 105.0, BW)],
    "8c1": [("ldn_trp_mile", 190.0, BWS), ("ldn_trp_400", 140.0, BW)],
    "8c2": [("tx4x4", 120.0, BW)],
    "8d": [("ldn_trp_100", 272.0, SL), ("cwg4x1", 400.0, {})],
    # 9 close
    "9a": [("money_count2", 0.0, {}), ("ioc_house_gg", 200.0, {}), ("rio_cnn", 65.0, {})],
    "9b": [("ldn_trp_100", 275.0, SL), ("cwg4x1", 405.0, SL)],
    "9c": [("tx4x4", 300.0, SL), ("athens_drone", 140.0, BWS)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 12.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"ioc_house_gg": "Olympic House tour · GG", "ioc_house_swiss": "Olympic House", "athens_drone": "KostasGur aerial · Athens 2004 venues",
          "torino_bwt": "Torino 2006 bobsleigh track · vlog", "montreal_cbc": "CBC News", "rio_bi": "Business Insider", "rio_cnn": "CNN",
          "rio_euronews": "Euronews", "cnbc_athletes_money": "CNBC", "ap_pells": "AP", "athletes_pay_newsau": "news.com.au",
          "doping_ap_2008": "AP", "retests_ap_45": "AP", "retests_ap_budgett": "AP", "zimbalist_boston": "Andrew Zimbalist · talk",
          "slc_bribery": "AP", "takahashi_ntv": "NTV", "nuzman_afp": "AFP", "nuzman_afp_presser": "AFP",
          "money_count": "StockVid", "money_count2": "Free Render Footage",
          "ldn_trp_100": "Total Running Productions", "ldn_trp_400": "Total Running Productions", "ldn_trp_mile": "Total Running Productions",
          "gst_fan_philly": "fan video · Philadelphia 2025", "tx4x4": "ATHLETE2M · UIL state 2026", "tate_state": "Stargazing Media · UIL state 2025",
          "cwg4x1": "Glasgow 2026 · RunVolt"}
BANNED_B = {"cnbc_athletes_money": [(235, 262)], "ioc_house_gg": [(85, 120), (395, 9999)], "torino_bwt": [(1380, 1460)],
            "montreal_cbc": [(70, 113.5), (125.1, 211)], "rio_bi": [(97, 9999)], "ap_pells": [(0, 30), (118, 9999)],
            "athletes_pay_newsau": [(4.6, 17.6), (22.95, 29.9), (36.1, 9999)],
            "gst_fan_philly": [(0, 345), (400, 412), (490, 500), (550, 560), (670, 680), (760, 9999)],
            "ldn_trp_100": [(480, 9999)], "ldn_trp_400": [(395, 9999)], "ldn_trp_mile": [(605, 9999)]}
CROPS_B = {"rio_bi": "crop=iw*0.70:ih*0.60:iw*0.15:0", "rio_euronews": "crop=iw*0.64:ih*0.64:iw*0.22:ih*0.10", "zimbalist_boston": "crop=iw*0.78:ih*0.78:iw*0.22:0", "cnbc_athletes_money": "crop=iw*0.88:ih*0.88:iw*0.04:ih*0.10",
           "montreal_cbc": "crop=iw*0.86:ih*0.86:iw*0.14:ih*0.07", "athens_drone": "crop=iw*0.84:ih*0.84:0:0",
           "torino_bwt": "crop=iw*0.9:ih*0.9:iw*0.05:ih*0.05"}
LAND_B = set()
