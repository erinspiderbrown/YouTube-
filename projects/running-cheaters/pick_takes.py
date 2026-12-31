"""Pick one take per part: PASS in tools/accent_gate.py (all gate logs), word count close to the script.
eleven_v4 often says a sentence twice: find the repeated block and keep one read (vo_keep.json raw-time ranges,
edges moved into measured silence later by procvo.py). Writes vo_picks.json + vo_keep.json; prints parts with no clean pass."""
import json, glob, re, os
S = "/tmp/claude-0/s/851109951036/scratchpad/rc"; P = "/home/user/YouTube-/projects/running-cheaters"
parts = json.load(open(f"{P}/parts.json"))
gate = {}
for f in sorted(glob.glob(f"{S}/gate*.log")):
    for l in open(f):
        m = re.match(r"(PASS|FAIL)\s+(\S+)\.mp3.*sim=([\d.]+)/([\d.]+)", l)
        if m: gate[m[2]] = (m[1], float(m[3]), float(m[4]))
tx = {}
for f in (f"{S}/tx_takes.json", f"{S}/tx_takes2.json", f"{S}/tx_takes3.json", f"{S}/tx_takes4.json", f"{S}/tx_takes5.json", f"{S}/tx_takes6.json", f"{S}/tx_takes7.json"):
    if os.path.exists(f): tx.update(json.load(open(f)))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("gon'", "gonna"))

def dedupe(words):
    """-> (kept word index ranges, n removed). Removes an immediate repeat w[i:i+n] == w[i+n:i+2n] (drop the FIRST copy when the
    repeat is at the very start, i.e. a false start; else the second), and a tail that restates the opening."""
    w = [norm(x[0]) for x in words]
    while w and not w[-1]: w.pop()   # whisper's trailing "-" on a cut-off word
    keep = [(0, len(w))]; removed = len(words) - len(w)
    for n in range(len(w) // 2, 1, -1):
        for i in range(len(w) - 2 * n + 1):
            if w[i:i + n] == w[i + n:i + 2 * n]:
                keep = [(0, i + n), (i + 2 * n, len(w))]; removed = n
                return [k for k in keep if k[1] > k[0]], removed
    for m in range(3, len(w) - 2):   # tail restates the opening (a cut-off second read)
        r = len(w) - m
        if 3 <= r <= m and w[m:-1] == w[:r - 1] and w[r - 1].startswith(w[-1]): return [(0, m)], r
    return keep, 0

FORCE = {}
picks, keeps, bad = {}, {}, []
for lab, text in parts.items():
    nw = len(text.split()); best = None
    for k, (st, mean, mn) in gate.items():
        if k.rsplit("_t", 1)[0] != lab or st != "PASS" or k not in tx: continue
        if lab in FORCE and k != FORCE[lab]: continue
        ws = tx[k]["words"]; rng, rem = dedupe(ws); kept = [ws[j] for a, b in rng for j in range(a, b)]
        _, rem2 = dedupe(kept); ratio = len(kept) / nw
        ok = rem2 == 0 and 0.7 <= ratio <= 1.2
        score = (ok, rem == 0, mean)
        if best is None or score > best[0]: best = (score, k, rng, ws, round(ratio, 2), " ".join(x[0] for x in kept))
    if best and best[0][0]:
        k, rng, ws = best[1], best[2], best[3]; picks[lab] = k
        if len(rng) > 1 or rng[0] != (0, len(ws)):
            R = []
            for a, b in rng:
                t0 = 0 if a == 0 else (ws[a - 1][2] + ws[a][1]) / 2
                t1 = 99 if b >= len(ws) else (ws[b - 1][2] + ws[b][1]) / 2
                R.append([round(t0, 2), round(t1, 2)])
            keeps[lab] = R; print("TRIM", lab, k, R, "|", best[5])
    else: bad.append((lab, best and (best[1], best[4], best[5])))
MANUAL = {"8b": ("8b_t1", [[0, 18.65]]), "10e": ("10e_t2", [[0, 16.2]])}  # repeat at take end cut in the gap
for lab, (k, R) in MANUAL.items():
    if lab in parts: picks[lab] = k; keeps[lab] = R; bad = [x for x in bad if x[0] != lab]
json.dump(picks, open(f"{P}/vo_picks.json", "w"), indent=1); json.dump(keeps, open(f"{P}/vo_keep.json", "w"), indent=1)
print(len(picks), "picked of", len(parts)); print("NEED:", bad)
