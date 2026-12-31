"""Fastest BU runners ever vs their own best anywhere else (World Athletics all-time lists, all results)."""
import json, re, sys, statistics as S, collections as C

def sec(t):
    m = re.match(r"(?:(\d+):)?(\d+(?:\.\d+)?)", t)
    return int(m[1] or 0) * 60 + float(m[2])

def f(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"

N = int(sys.argv[2]) if len(sys.argv) > 2 else 25
for ev in sys.argv[1].split(","):
    R = json.load(open(f"at/{ev}.json"))
    A = C.defaultdict(lambda: ([], []))
    for r in R:
        if r["venue"].startswith("Boston, MA"): continue  # unnamed Boston track, may be BU itself
        bu = "Boston Univ" in r["venue"]
        A[r["athlete"]["id"]][0 if bu else 1].append(
            (sec(r["result"]), r["ISODate"], r["venue"], r["athlete"]["name"], r["athlete"]["nationalityCode"]))
    limit = max(sec(r["result"]) for r in R)
    top = sorted((min(b), sorted(e)) for b, e in A.values() if b)[:N]
    print(f"\n##### {ev}: {len(R)} results down to {f(limit)}; top {N} at BU")
    gaps, gin, missing = [], [], 0
    for i, (b, e) in enumerate(top, 1):
        ind = [x for x in e if "(i)" in x[2]]
        o, n = (e[0] if e else None), (ind[0] if ind else None)
        if o: gaps.append(o[0] - b[0])
        else: missing += 1
        if n: gin.append(n[0] - b[0])
        print(f"{i:2d} {b[3][:26]:26s} {b[4]} BU {f(b[0])} {b[1]} | else "
              + (f"{f(o[0])} {o[0]-b[0]:+6.2f} {o[1]} {o[2][:38]:38s}" if o else f"none under {f(limit)}{'':42s}")
              + (f" | indoor {f(n[0])} {n[0]-b[0]:+6.2f} {n[2][:26]}" if n else " | indoor none listed"))
    for lab, g in (("best anywhere else", gaps), ("best at another indoor track", gin)):
        if g: print(f"  vs {lab}: n={len(g)} BU faster by mean {S.mean(g):+.2f}s median {S.median(g):+.2f}s; BU is the PB for {sum(x > 0 for x in g)}/{len(g)}")
    print(f"  no other mark on the list: {missing}")
