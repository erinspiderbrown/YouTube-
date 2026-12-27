# BU track video: research (27 Dec 2026)
User brief: "the most fraudulent track in America gets shut down"; explain how the track is built, the science, inflated mile/3k/5k times, pros and college athletes who only run fast there.

## Confirmed
- World Athletics, 2027 Worlds: times from 200 m+ races on short (200 m) tracks can't meet entry standards; still count for world rankings; oversized tracks still count (Citius 26 May 2026; Yahoo/FloSports 2 Dec 2026). Rule covers EVERY 200 m track, doesn't name BU. "Clearly aimed at BU's magic track" is Citius's opinion.
- BU opener meet info (Dec 2024 PDF): "In 2023, 56% of NCAA Indoor Qualifying performances in the Mile, 3k, and 5k occurred at Boston University home meets, including all 16 men's qualifiers in the 5000m."
- 2026 NCAA indoor: 53 of 96 qualifiers in mile/3k/5k (55.2%) ran the mark at BU; men's 3k 14 of 16 (golobos.com 3 Dec 2026).
- BU opener 5 Dec 2026: 18 men under 13:30 (FloTrack). Meet went ahead; the track is open.
- Track: 200 m, 6 lanes, wood frame + rubber-coated plywood, asymmetric bank up to 18 deg, opened 2002 (BU Today 2023). BU coach Gabe Sanders: "We've been accused, formally, of having an illegal track"; he answered with NCAA certification paperwork.
- Harvard tuned track (McMahon & Greene): home runners ~3% faster, visitors ~2% (via Geoff Burns 2022; also had a ~10 deg bank).
- Burns guess: BU worth ~2.5 s in the mile vs steel-framed track, self-described "napkin" speculation.
- Fisher 12:44.09 at BU 14 Feb 2025; outdoor best then 12:46.96, only 2.87 s apart.
- NCAA 2026-27 criteria p.4 (updated 10/06/2026): D-I ended altitude and track-size conversions; only banked tracks over 220 yards excluded. BU raw times STILL COUNT.

## Not true / not found
- WA calling BU fraudulent: not found. Track shut down: no. NCAA rejecting BU times: no, the rule book says otherwise.
- "BU track is two meters short" = LetsRun April Fools, 1 Apr 2025. NEVER use.
- "15-22 seconds slower everywhere else": unproven. Needs athlete-by-athlete BU vs best-elsewhere table (TFRRS / World Athletics). Championship finals are tactical, don't use them as the comparison.

LetsRun and Athletic Business refuse automated reads. No FloTrack footage.

## Time comparison (World Athletics season lists; in progress)
- Source: worldathletics.org season top lists, all results, venue on every mark. `wa_pull.js` downloads, `bu_compare.py` compares each runner with themselves in the same season (Nov-Dec counts with the next year).
- TFRRS blocks automated access and names Claude's bots in robots.txt: not used, don't work around it.
- 2026 mile, men: 390 runners raced BU and elsewhere. Average BU time 2.65 s faster than their average elsewhere; best vs best 1.28 s faster. Women (301): 2.63 s and 1.04 s.
- Dempsey (Seattle, oversized track) shows a BIGGER mile gap than BU (men 2.92 s best vs best). Must be stated.
- Caveat: BU meets are paced and runners target them, so the gap is track + field + pacing, not the track alone.

## Fastest at BU vs their best anywhere else (World Athletics all-time lists)
- Full tables: `top100_5000.txt`, `top100_mile.txt` (`bu_top.py`). List floors: 5000 13:30.00, mile 3:56.00.
- 5000, top 30 at BU: vs best ANYWHERE else the average gap is about zero (BU 0.08 s slower), BU is the PB for 18 of 29. Vs best at another INDOOR track: 18.3 s faster at BU, 9 of 9.
- Mile, top 30 at BU: vs anywhere else BU is 0.40 s slower on average (PB for 11 of 28); vs other indoor tracks 1.36 s faster (17 of 24).
- "Boston, MA (USA) (i)" with no track name may be BU (e.g. 26 Feb 2017), so those marks are excluded.
- Other-indoor 5000s are often tactical championship finals: say so if the 18 s is used.
- Don't say "none of them can repeat it anywhere else": Fisher, Young, Mills, Blanks, Robinson, Ahmed ran near or faster outdoors.

## Season averages, 2025 + 2026 seasons (`season_compare_2025_26.txt`; n = runner-seasons, same runner, same season)
BU average vs their average at OTHER INDOOR tracks (BU faster by): men mile 2.76 s (728), 3000 6.27 s (647), 5000 13.63 s (407); women mile 2.96 s (600), 3000 6.28 s (627), 5000 10.91 s (386).
- Men's 5000, best vs best other indoor: 13.05 s, faster at BU 79% of the time. Against best ANYWHERE incl. outdoors: 1.81 s average, 0.13 s median (basically even). Women's 5000 vs anywhere: BU 2.18 s SLOWER.
- Seattle's Dempsey (oversized) beats BU's gap in every event. Never say "no other indoor track": say "no other 200 m track" and check JDL (small positive in the 3000 only).

## FINAL season averages, 2023-2026 (`season_compare_2023_26.txt`) - USE THESE in the script
BU average vs own average at OTHER INDOOR tracks, same season (runner-seasons): men mile 2.58 s (1233), 3000 6.75 s (1069), 5000 13.76 s (756); women mile 2.94 s (1006), 3000 6.89 s (1078), 5000 10.84 s (678).
- Men's 5000 best vs best other indoor: 13.72 s, faster at BU 80%. Best vs best outdoors: 1.07 s average, median 0.70 s slower at BU. Women's 5000 best vs best outdoors: 1.62 s slower at BU.
- Dempsey still shows a bigger gap than BU in all six (best there vs best everywhere else).
