"""python3 tools/session/vidiq_download.py OUTDIR name=uploadId [name=uploadId ...]   after vidiq_job_poll says completed."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _log import tail
t, ps, out = tail(), [], sys.argv[1]; os.makedirs(out, exist_ok=True)
for a in sys.argv[2:]:
    n, u = a.split("="); m = re.findall(r'https://storage\.googleapis\.com/vidiq-user-videos/[^"\\ ]*?' + re.escape(u) + r'\.mp4\?[^"\\ ]+', t)
    if not m: print("no url", n); continue
    ps.append((n, subprocess.Popen(["curl", "-sSf", "-o", f"{out}/{n}.mp4", m[-1]])))
for n, p in ps: print(n, p.wait())
