"""B-roll beats per VO part for the Hunter Woodhall video (Dec 2026), "The Dark Side Of Hunter Woodhall".
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
Sources: CBS Mornings profile, KSL 2015 high-school feature, Tara and Hunter vlogs (Paris gold, both DQ'd,
Worlds heartbreak 2023, USATF 2025 foam block, F1 Austin, Tara's world title, Drake 2025, Cadence), Hunter's own
TikToks (prosthetic shop, responding post), Team USA profile (Paralympic broadcast inserts banned), GQ, Ellen,
youthrunnermag + Drake Relays press conference, Deloitte, Ready Set Go, Beyond the Race.
No NBC/Peacock (Access Hollywood dropped), no Paralympic/Olympic broadcast, Worlds broadcast, Diamond League,
RunnerSpace or Flo footage."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # the famous version: gold, wife, a million subs
    "1a": [("ksl2015", 26.5, {}), ("ellen", 17.4, {}), ("paragold_vlog", 260.0, SL), ("paragold_vlog", 600.0, {}), ("gq", 48.0, {})],
    "1b": [("cbs", 195.0, {}), ("paragold_vlog", 1000.0, {}), ("deloitte", 330.0, BW)],
    # talk like an Olympian / last / missing / beefing
    "1c": [("drake_presser", 33.0, {}), ("drake25", 46.0, BW), ("heartbreak23", 990.0, BW), ("usas_vlog", 915.0, BW)],
    "1d": [("tara_worldchamp", 970.0, {}), ("bothdq_vlog", 300.0, BW)],
    # childhood
    "2a": [("ellen", 17.4, {}), ("ksl2015", 19.8, {}), ("ksl2015", 46.2, {}), ("ellen", 26.1, {})],
    "2b": [("ksl2015", 52.8, {}), ("ksl2015", 79.0, SL), ("ksl2015", 99.0, {}), ("ksl2015", 141.0, {})],
    "2c": [("ellen", 52.2, {}), ("ellen", 84.0, {}), ("ellen", 115.0, {}), ("cbs", 148.0, {})],
    "2d": [("cbs", 195.0, {}), ("paragold_vlog", 245.0, {})],
    # Olympic talk
    "3a": [("btr", 87.0, {}), ("deloitte", 368.0, {}), ("rsg_hate", 345.0, {}), ("teamusa42", 45.0, {})],
    "3b": [("teamusa42", 7.5, {}), ("teamusa42", 40.0, {}), ("teamusa42", 103.0, SL), ("teamusa42", 60.0, {})],
    # Drake 2025
    "3c": [("firstcomp25", 900.0, {}), ("firstcomp25", 960.0, {}), ("firstcomp25", 1200.0, {})],
    "3d": [("firstcomp25", 1500.0, BW), ("drake25", 20.0, BWS)],
    "3d2": [("drake_presser", 120.0, {}), ("firstcomp25", 1810.0, {}), ("drake25", 70.0, {})],
    "3e": [("drake25", 100.0, BW), ("firstcomp25", 1890.0, BW)],
    "3f": [("deloitte", 760.0, {}), ("deloitte", 1305.0, {}), ("f1", 316.0, {}), ("deloitte", 1450.0, {})],
    # Worlds 2023: one centimetre
    "4a": [("heartbreak23", 225.0, {}), ("heartbreak23", 300.0, {}), ("heartbreak23", 400.0, {})],
    "4b": [("heartbreak23", 1043.0, {}), ("heartbreak23", 1060.0, SL), ("heartbreak23", 930.0, {}), ("heartbreak23", 1080.0, {})],
    "4c": [("heartbreak23", 987.0, BWS), ("heartbreak23", 520.0, BW)],
    "4d": [("heartbreak23", 1100.0, {}), ("heartbreak23", 1200.0, {})],
    # 2025: 45.70, Tara's title, the pull-out, the race-car vlog
    "4e": [("usas_vlog", 600.0, {}), ("unexpected", 4.0, {}), ("unexpected", 16.0, {}), ("unexpected", 44.0, {})],
    "4f": [("tara_worldchamp", 330.0, {}), ("tara_worldchamp", 500.0, {}), ("tara_worldchamp", 965.0, {}), ("tara_worldchamp", 1020.0, BW)],
    "4g": [("f1", 300.0, {}), ("f1", 316.0, SL)],
    "4h": [("f1", 383.0, {}), ("f1", 664.0, {}), ("paragold_vlog", 600.0, BW)],
    "4i": [("paragold_vlog", 300.0, BW), ("usas_vlog", 600.0, {})],
    "4j": [("tara_worldchamp", 975.0, {}), ("f1", 735.0, BW)],
    # the arguments
    "5a": [("responding", 4.0, {}), ("responding", 20.0, {})],
    "5b": [("usas_vlog", 100.0, {}), ("usas_vlog", 255.0, {}), ("rsg_hate", 1200.0, BW)],
    "5c": [("responding", 34.0, BW), ("responding", 48.0, BW)],
    "5d": [("unexpected", 2.0, {}), ("unexpected", 8.0, {}), ("unexpected", 32.0, {})],
    "5e": [("btr", 870.0, {}), ("rsg_hate", 2300.0, {}), ("gq", 192.0, {})],
    "5f": [("gq", 410.0, {}), ("btr", 2100.0, BW), ("rsg_hate", 3200.0, BW)],
    # rules: foam block 2025
    "6a": [("usas_vlog", 906.0, {}), ("usas_vlog", 930.0, {}), ("usas_vlog", 550.0, {})],
    "6b": [("usas_vlog", 625.0, {}), ("bothdq_vlog", 45.0, {}), ("bothdq_vlog", 221.0, SL)],
    "6c": [("bothdq_vlog", 300.0, {}), ("bothdq_vlog", 340.0, BW), ("bothdq_vlog", 697.0, {})],
    # the business
    "7a": [("cadence", 380.0, {}), ("cadence", 736.0, {}), ("deloitte", 1500.0, {})],
    "7b": [("paragold_vlog", 260.0, {}), ("tara_worldchamp", 340.0, BW), ("cadence", 790.0, BW)],
    "7c": [("bothdq_vlog", 60.0, {}), ("bothdq_vlog", 285.0, {}), ("bothdq_vlog", 221.0, {})],
    "7d": [("f1", 100.0, BW), ("cadence", 540.0, BW), ("f1", 864.0, BW)],
    "7e": [("rsg_hate", 2700.0, {}), ("gq", 700.0, {}), ("drake_presser", 400.0, {})],
    # close
    "8a": [("paragold_vlog", 245.0, SL), ("cbs", 148.0, {}), ("ksl2015", 26.4, {})],
    "8b": [("ksl2015", 141.0, BWS), ("heartbreak23", 990.0, BW), ("bothdq_vlog", 60.0, BW), ("responding", 40.0, BW)],
    "8c": [("ksl2015", 99.0, BWS)],
    "8d": [("tara_worldchamp", 1090.0, {}), ("paragold_vlog", 1320.0, BW)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 14.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"cbs": "CBS Mornings", "ksl2015": "KSL Sports, 2015", "paragold_vlog": "Tara and Hunter",
          "bothdq_vlog": "Tara and Hunter", "heartbreak23": "Tara and Hunter", "usas_vlog": "Tara and Hunter",
          "f1": "Tara and Hunter", "tara_worldchamp": "Tara and Hunter", "cadence": "Tara and Hunter",
          "firstcomp25": "Tara and Hunter", "teamusa42": "Team USA", "unexpected": "Hunter Woodhall",
          "responding": "Hunter Woodhall", "gq": "GQ Sports", "ellen": "TheEllenShow",
          "drake25": "youthrunnermag", "drake_presser": "Drake Relays", "deloitte": "Deloitte",
          "rsg_hate": "Ready Set Go podcast", "btr": "Beyond the Race"}
# banned seconds: Paralympic/Worlds broadcast inserts, broadcast-looking "OFFICIAL RESULTS" clips, TikTok profanity card,
# ad reads, studio intro with broadcast bug, end cards
BANNED_B = {"teamusa42": [(2, 6), (21, 31), (54, 59), (69, 74), (91, 97), (114, 999)],
            "heartbreak23": [(112, 175)],
            "ellen": [(165, 205), (240, 270), (345, 365), (560, 999)],
            "responding": [(0, 3.5)],
            "btr": [(1120, 1180)],
            "rsg_hate": [(0, 100), (2740, 2780)],
            "cbs": [(312, 999)],
            "deloitte": [(0, 60), (2180, 9999)]}
CROPS_B = {"cbs": "crop=iw*0.88:ih*0.88:iw*0.06:0", "ksl2015": "crop=iw*0.82:ih*0.82:iw*0.18:0",
           "ellen": "crop=iw*0.86:ih*0.86:iw*0.14:0", "rsg_hate": "crop=iw*0.9:ih*0.9:0:0"}
LAND_B = set()
