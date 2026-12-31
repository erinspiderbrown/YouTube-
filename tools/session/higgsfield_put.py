"""python3 tools/session/higgsfield_put.py MEDIA_ID FILE CONTENT_TYPE [...]   between media_upload and media_confirm."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _log import tail
t = tail()
for i, f, c in (sys.argv[k:k + 3] for k in range(1, len(sys.argv), 3)):
    u = re.sub(r"\\+u0026", "&", re.findall(r"https://upload\.higgsfield\.ai/[^\s'\"\\]*" + re.escape(i) + r"\.\w+\?(?:[^\s'\"\\]|\\+u0026)+", t)[0])
    print(i[:8], subprocess.run(["curl", "-g", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "PUT", "-H", "Content-Type: " + c, "-H", "If-None-Match: *", "--data-binary", "@" + f, u], capture_output=True, text=True).stdout)
