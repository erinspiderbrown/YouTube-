"""B-roll beats per VO part for the Asafa Powell video (Dec 2026). Identity TWO CLOCKS (ap_kinds.py).
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
Race footage: fan-shot from the stands (London 2012, Beijing 2008, Berlin 2009) and pre-Diamond-League meet re-uploads
(Athens 2005, Gateshead 2006, Zurich 2006 Golden League, Rieti 2007, Lausanne 2008, Melbourne 2006).
No NBC/Peacock/Universal Sports, Olympic broadcast, Worlds broadcast, Diamond League, RunnerSpace or Flo footage."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    "1a": [("tv_wr977", 21.0, {}), ("tv_wr977", 160.0, {}), ("tv_laus972", 76.0, {}), ("tv_zurich", 200.0, {})],
    "1b": [("fan_lon12b", 22.0, {}), ("fan_ber09", 12.0, {}), ("fan_lon12b", 50.0, SL), ("fan_bei08", 26.0, BW)],
    "1c": [("statue", 15.0, {}), ("apnews", 1.0, BW), ("apnews", 11.0, BWS)],
    "1d": [("fan_lon12c", 30.0, {}), ("tv_zurich", 335.0, SL), ("tv_gates06", 60.0, {})],
    "2a": [("lignano", 40.0, {}), ("lignano", 75.0, {}), ("tv_gates06", 60.0, {})],
    "2b": [("tv_gates06", 31.0, {}), ("tv_gates06", 37.0, SL), ("fan_ber09", 3.0, BW)],
    "2c": [("tv_wr977", 42.0, {}), ("tv_wr977", 105.0, {}), ("tv_wr977", 250.0, BW)],
    "2d": [("tv_wr977", 84.0, {}), ("tv_wr977", 145.0, SL)],
    "3a": [("tv_wr977", 186.0, {}), ("tv_wr977", 210.0, {}), ("tv_wr977", 231.0, {})],
    "3b": [("tv_gates06", 75.0, BWS), ("tv_zurich", 156.0, BW)],
    "3c": [("tv_gates06", 79.0, {}), ("tv_zurich", 210.0, {}), ("tv_zurich", 290.0, {}), ("tv_cwg06", 60.0, {})],
    "3d": [("tv_zurich", 160.0, {}), ("tv_zurich", 96.0, SL)],
    "4a": [("tv_laus972", 1.0, {}), ("tv_laus972", 100.0, {}), ("tv_rieti", 60.0, {})],
    "4b": [("tv_rieti", 200.0, BW), ("tv_laus972", 140.0, BWS)],
    "4c": [("apnews", 3.0, BW), ("apnews", 12.0, BW), ("tv_zurich", 92.0, BW)],
    "4d": [("tv_zurich", 335.0, BWS)],
    "4e": [("tv_laus972", 50.0, BW), ("tv_zurich", 45.0, {}), ("tv_gates06", 70.0, BW)],
    "4f": [("tv_rieti", 95.0, {}), ("tv_rieti", 112.0, {}), ("tv_rieti", 125.0, SL)],
    "5a": [("fan_bei08", 2.0, {}), ("fan_ber09", 19.0, {}), ("tv_laus972", 108.0, {})],
    "5b": [("fan_bei08", 36.5, {}), ("tv_stock08", 5.0, {})],
    "5c": [("tv_stock08", 20.0, {}), ("tv_stock08", 58.0, {}), ("fan_bei08", 26.0, {}), ("fan_bei08", 31.0, SL)],
    "5d": [("tv_laus972", 2.0, {}), ("tv_laus972", 76.0, {}), ("tv_laus972", 111.0, {}), ("tv_laus972", 120.0, {})],
    "5e": [("tv_laus972", 40.0, {}), ("fan_bei08", 47.0, BW)],
    "6a": [("fan_ber09", 2.0, {}), ("fan_ber09", 8.0, {})],
    "6b": [("fan_ber09", 13.0, {}), ("fan_ber09", 16.5, SL), ("fan_ber09", 21.0, {})],
    "7a": [("tv_laus972", 55.0, BW), ("tv_rieti", 222.0, BW), ("tv_cwg06", 150.0, BW)],
    "7b": [("fan_lon12b", 40.0, {}), ("fan_lon12b", 51.0, {}), ("fan_lon12c", 33.0, SL), ("fan_lon12a", 50.0, {})],
    "7c": [("fan_lon12c", 44.0, BW), ("fan_lon12a", 54.0, BW)],
    "8a": [("gleaner13", 60.0, {}), ("gleaner13", 30.0, {}), ("apnews", 0.5, BW)],
    "8b": [("gleaner13", 120.0, {}), ("lignano", 15.0, {}), ("lignano", 45.0, {})],
    "8c": [("francis_radio", 12.0, {}), ("gleaner13", 180.0, {})],
    "8d": [("apnews", 13.0, BWS), ("apnews", 5.0, BW)],
    "9a": [("tv_zurich", 335.0, BW), ("fan_ber09", 21.0, BW)],
    "9b": [("apnews", 1.5, BWS), ("coachvlog", 160.0, BW)],
    "9c": [("tv_cwg06", 60.0, {}), ("tv_cwg06", 120.0, SL), ("tv_cwg06", 140.0, {})],
    "10a": [("statue", 20.0, {}), ("statue", 100.0, {}), ("tv_cwg06", 50.0, {})],
    "10b": [("hotones", 545.0, {})],
    "10c": [("tv_gates06", 33.0, {}), ("tv_laus972", 120.0, {}), ("fan_lon12b", 51.0, BWS)],
    "11a": [("statue", 30.0, {}), ("statue", 50.0, {}), ("statue", 140.0, {})],
    "11b": [("coachvlog", 166.0, {}), ("coachvlog", 440.0, {}), ("coachvlog", 600.0, {})],
    "11c": [("tv_zurich", 335.0, SL), ("tv_wr977", 189.0, SL), ("fan_lon12c", 30.0, BW)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 14.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"tv_wr977": "TV re-upload · Athens 2005", "tv_laus972": "TV re-upload · Lausanne 2008", "tv_zurich": "TV re-upload · Zurich 2006",
          "tv_rieti": "TV re-upload · Rieti 2007", "tv_gates06": "TV re-upload · Gateshead 2006", "tv_cwg06": "TV re-upload · Melbourne 2006",
          "tv_stock08": "fan video · Stockholm 2008", "fan_lon12a": "fan video · London 2012", "fan_lon12b": "fan video · London 2012",
          "fan_lon12c": "fan video · London 2012", "fan_bei08": "fan video · Beijing 2008", "fan_ber09": "fan video · Berlin 2009",
          "statue": "Television Jamaica", "apnews": "AP Archive", "lignano": "NTD", "coachvlog": "The Powells", "wedding": "JBN",
          "gleaner13": "Jamaica Gleaner", "francis_radio": "radio interview, July 2013", "francis09": "Chat-Bout.net",
          "rsg_fail": "Ready Set Go podcast", "rsg_974": "Ready Set Go podcast", "rsg_bolt": "Ready Set Go podcast", "rsg_wr": "Ready Set Go podcast",
          "pow_gatlin": "The Powells podcast", "pow_gay": "The Powells podcast", "hotones": "Hot Ones Caribbean"}
# banned seconds: results/lower-third graphics, news intros, subscribe cards, the Vybz Kartel story in the Gleaner package
BANNED_B = {"tv_zurich": [(0, 12)], "tv_rieti": [(0, 6), (232, 999)], "tv_gates06": [(0, 21)], "tv_cwg06": [(215, 999)],
            "wedding": [(0, 8), (17, 34), (126, 999)], "gleaner13": [(290, 999)], "fan_bei08": [(20.5, 24.5), (42.5, 45.5)],
            "fan_lon12c": [(53.5, 999)], "francis09": [(0, 22)],
            "apnews": [(21.5, 41)], "statue": [(35, 48)]}   # apnews 21.5-41 is Tyson Gay training; statue 35-48 is an Olympic broadcast insert
CROPS_B = {"statue": "crop=iw*0.72:ih*0.72:iw*0.14:0", "lignano": "crop=iw*0.8:ih*0.8:iw*0.1:0"}   # crop off the TV lower thirds
LAND_B = set()
