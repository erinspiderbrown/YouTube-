"""B-roll beats per VO part for the Bobby Kersee video (Dec 2026), "Bobby Kersee's dark side".
Shots (src, source second, options) are spread evenly over each part; B-roll audio is muted.
Sources: CITIUS MAG / TrackalertsTV interviews with Kersee (2024), 1988 TV profiles of Kersee and Jackie (Jim Muchmore archive),
"Gail Devers: On Track" (90s doc, Kersee coaching her at UCLA), Flo Jo: A Daughter's Love, Greatest Sports Legends (1992),
PBS Groundbreakers (Getty photo montage of Flo-Jo / 1988 trials), BBC Influential and GAC interviews with Jackie,
Graham Bensinger's Victor Conte interview, a fan video of the 2024 trials 800 final (Mu's fall), The Pivot and LetsRun (Mu),
LetsRun Track Talk (LA Grand Prix pull-out, the Mu split), Bodega Track (Sydney training at Drake Stadium), Ready Set Go (Devers).
No NBC/Peacock, Olympic broadcast (1984/88/92 inserts banned below), Worlds, Diamond League, RunnerSpace or Flo footage."""
import json, os
SL = dict(slow=0.6); BW = dict(bw=1); BWS = dict(bw=1, slow=0.6); LB = dict(lb=1)
_PO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts_off.json")))
_ORD = sorted(_PO, key=_PO.get)
SHOTS = {
    # Mu down at the 2024 trials -> "I've coached it, I've preached it"
    "1a": [("fan_mufall", 69.0, BWS), ("fan_mufall", 145.0, BW), ("fan_mufall", 164.0, BW), ("citius_kersee", 30.0, {})],
    # the résumé: Jackie 1988, Flo-Jo, Devers, Sydney
    "1b": [("devers_kersee", 22.5, {}), ("pbs_jjk", 50.0, {}), ("devers_kersee", 31.5, {}), ("syd_train", 819.0, {})],
    # drugs, stars walking out, control
    "1c": [("conte_jjk", 75.0, BW), ("pbs_jjk", 11.5, BW), ("pivot_mu", 280.0, BW), ("citius_kersee", 474.0, BW)],
    "1d": [("citius_kersee", 186.0, {}), ("citius_kersee", 474.0, SL)],
    # youth prisons -> brought it to the track
    "2a": [("devers_kersee", 67.5, BW), ("citius_kersee", 30.0, {}), ("devers_kersee", 85.5, {})],
    # World Class Athletic Club, coach + manager
    "2b": [("devers_kersee", 166.5, {}), ("citius_kersee", 90.0, {}), ("devers_kersee", 175.5, {})],
    # married Jackie 1986; Al + Florence; family = power
    "2c": [("bbc_jjk", 1046.0, {}), ("flojo_doc", 2484.0, {}), ("bbc_jjk", 1050.0, {}), ("pbs_jjk", 23.0, {})],
    # not soft with any of them -> Devers soundbite
    "2d": [("devers_kersee", 67.5, {}), ("devers_kersee", 175.5, {})],
    # 1988 trials, 10.49 (Indianapolis)
    "3a": [("pbs_jjk", 82.0, {}), ("flojo_doc", 2652.0, {}), ("pbs_jjk", 116.0, SL)],
    # wind gauge 0.0 vs 4+ m/s -> "listen to how Bobby talk"
    "3b": [("pbs_jjk", 86.0, {}), ("pbs_jjk", 98.0, {}), ("pbs_jjk", 74.0, BW), ("pbs_jjk", 94.0, SL), ("ta_kersee", 20.0, {})],
    # Flo-Jo left him weeks later
    "3c": [("flojo92", 50.0, {}), ("flojo_doc", 1664.0, BW), ("pbs_jjk", 52.0, {})],
    # Al took over, three golds
    "3d": [("pbs_jjk", 122.0, {}), ("pbs_jjk", 124.0, SL), ("flojo_doc", 1606.0, {})],
    # retired Feb 1989, before year-round testing
    "3e": [("flojo_doc", 1752.0, {}), ("pbs_jjk", 30.0, BW), ("flojo92", 75.0, BW)],
    # "a drug coach"
    "4a": [("citius_kersee", 534.0, BW), ("citius_kersee", 618.0, BW)],
    # Angela Bailey under oath
    "4b": [("devers_kersee", 274.5, BW), ("citius_kersee", 140.0, BW), ("devers_kersee", 184.5, BW)],
    # Darrell Robinson / growth hormone claim
    "4c": [("flojo_doc", 1660.0, BWS), ("flojo92", 45.0, BW), ("flojo_doc", 2672.0, BW)],
    # Bobby denied it
    "4d": [("citius_kersee", 330.0, {}), ("ta_kersee", 28.0, {}), ("citius_kersee", 618.0, {})],
    # Victor Conte
    "4e": [("conte_jjk", 15.0, {}), ("conte_jjk", 45.0, {}), ("conte_jjk", 210.0, {})],
    # Jackie denied; Phillips, Foster, Harper
    "4f": [("bbc_jjk", 310.0, {}), ("jjk_ato", 258.0, {}), ("bbc_jjk", 126.0, {}), ("conte_jjk", 285.0, BW)],
    # the pattern: Bailey 85, Flo-Jo 88, Devers 2001
    "5a": [("flojo92", 70.0, BW), ("devers_kersee", 130.5, BW), ("rsg_devers", 1360.0, BW), ("citius_kersee", 690.0, BW)],
    "5b": [("pivot_mu", 214.0, {}), ("fan_mufall", 150.0, BW)],
    # Mu arrives 2022, already champion
    "6a": [("pivot_mu", 115.0, {}), ("lr_mutrain", 75.0, {}), ("pivot_mu", 446.0, {})],
    "6b": [("lr_mutrain", 215.0, {})],
    # 1500 move; "no, no, no" on the 400
    "6c": [("lr_bobby_syd", 148.0, {}), ("citius_kersee", 420.0, {}), ("lr_mutrain", 395.0, {})],
    # zero open 400s
    "6d": [("lr_musplit", 650.0, {}), ("pivot_mu", 621.0, {}), ("citius_kersee", 250.0, {})],
    # hamstring, the trials fall, 2025
    "6e": [("fan_mufall", 5.0, {}), ("fan_mufall", 11.5, {}), ("fan_mufall", 66.5, BWS), ("fan_mufall", 160.0, BW)],
    # she leaves for Dallas
    "6f": [("lr_musplit", 30.0, {}), ("pivot_mu", 160.0, BW)],
    # "nothing I regret"; the media's reaction
    "6g": [("lr_musplit", 290.0, {}), ("lr_musplit", 1250.0, {}), ("citius_kersee", 378.0, BW)],
    # Sydney with Bobby, records
    "7a": [("syd_train", 483.0, {}), ("syd_train", 539.0, SL), ("syd_train", 595.0, {})],
    # barely races; pulled from the LA Grand Prix; his explanation
    "7b": [("lr_bobby_syd", 78.0, {}), ("lr_bobby_syd", 90.0, {}), ("citius_kersee", 240.0, {}), ("syd_train", 650.0, {})],
    # "the world's loss", "weakness of our sport"
    "7c": [("citius_kersee", 140.0, {}), ("citius_kersee", 300.0, {}), ("ta_kersee", 5.0, {})],
    # crying at practice, the emotion wheel
    "7d": [("syd_train", 637.0, BW), ("syd_train", 791.0, BW), ("syd_train", 60.0, BW)],
    # the résumé vs the pattern
    "8a": [("devers_kersee", 202.5, {}), ("citius_kersee", 690.0, {}), ("bbc_jjk", 64.0, {})],
    # he decides everything
    "8b": [("devers_kersee", 166.5, {}), ("devers_kersee", 274.5, {}), ("devers_kersee", 22.5, {})],
    # close
    "8c": [("citius_kersee", 700.0, BW), ("devers_kersee", 360.0, BW), ("citius_kersee", 174.0, BWS)],
}
def _beats():
    out = {}
    for i, p in enumerate(_ORD):
        nxt = _PO[_ORD[i + 1]] if i + 1 < len(_ORD) else _PO[p] + 14.0
        sh = SHOTS.get(p, []); n = len(sh); dur = nxt - _PO[p]
        out[p] = [(f"+{round(dur * j / n, 2)}", s, ss, o) for j, (s, ss, o) in enumerate(sh)]
    return out
BEATS = _beats()
TAGS_B = {"citius_kersee": "CITIUS MAG", "citius_sage": "CITIUS MAG", "ta_kersee": "TrackalertsTV",
          "conte_jjk": "Graham Bensinger · In Depth", "devers_kersee": "Gail Devers: On Track",
          "fan_mufall": "fan video · 2024 U.S. trials", "flojo_doc": "Flo Jo: A Daughter's Love",
          "flojo92": "Greatest Sports Legends, 1992", "bbc_jjk": "BBC News · Influential", "jjk_ato": "Global Athletics Conference",
          "lr_bobby_syd": "LetsRun.com", "lr_musplit": "LetsRun.com", "lr_mutrain": "LetsRun.com",
          "pbs_jjk": "PBS · Groundbreakers", "pivot_mu": "The Pivot Podcast",
          "prof88a": "1988 TV profile · Jim Muchmore archive", "prof88b": "1988 profile · Jim Muchmore archive",
          "rsg_devers": "Ready Set Go podcast", "rsg_gatlin_mu": "Ready Set Go podcast", "syd_train": "Bodega Track"}
# banned seconds: Olympic broadcast inserts (LA84 / Seoul 88 / Barcelona 92), TV race broadcasts, lower-third name cards,
# title/intro cards, subscribe animations, end credits, the stadium video board (shows the TV feed) in the fan video
BANNED_B = {"fan_mufall": [(18, 28), (125, 132), (180, 999)],
            "conte_jjk": [(0, 11), (332, 999)],                      # title card + JJK 1992 Olympic photo, end card
            "devers_kersee": [(0, 10), (44, 56), (369, 452), (550, 999)],   # title, "GAIL DEVERS" lower third, Barcelona 92 race insert, credits
            "flojo92": [(12, 17), (24, 30), (86, 999)],              # Valerie Brisco / Bob Kersee lower thirds, SRP end card
            "flojo_doc": [(115, 131), (1690, 1716), (2698, 2770), (2800, 9999)],   # title, Seoul 88 lineup/podium, text timelines, credits
            "jjk_ato": [(0, 62), (628, 999)],                        # GAC card, Seoul 88 broadcast clips, lower third, end card
            "pbs_jjk": [(3, 10), (16, 21), (127.5, 135), (222, 999)],  # TV race (1988), JJK lower third, Seoul 200 broadcast, Seoul feed + Billie Jean + PBS card
            "prof88a": [(4, 22), (26, 36), (186, 999)],              # lower thirds; 186+ is the Fred Thompson segment
            "prof88b": [(0, 58), (75, 318), (385, 448), (468, 682), (700, 890), (910, 1384), (1400, 9999)],   # LA84/Seoul Olympic broadcast footage
            "rsg_devers": [(2396, 2404)],                            # TV hurdles race insert
            "rsg_gatlin_mu": [(14, 19), (41, 48)],                   # NBC trials broadcast inserts
            "ta_kersee": [(35, 62), (155, 162), (392, 999)],         # subscribe/comment animations
            "bbc_jjk": [(0, 12), (1330, 9999)]}                      # BBC title, credits
CROPS_B = {"conte_jjk": "crop=iw*0.8:ih*0.8:iw*0.2:0",               # crop off the In Depth bug (bottom-left)
           "rsg_devers": "crop=iw*0.88:ih*0.88:0:0"}                 # crop off the RSG bug (bottom-right)
LAND_B = set()
