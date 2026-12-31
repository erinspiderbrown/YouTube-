"""python3 tools/session/vidiq_upload.py UPLOADID FILE.mp4   after vidiq_video_upload with localFile; then call vidiq_video_upload with uploadId until ready."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _log import tail
i, f = sys.argv[1:3]; n = str(os.path.getsize(f))
m = re.search(r"https://storage\.googleapis\.com/vidiq-user-videos/[^' ]*?" + re.escape(i) + r"\.mp4\\+0077[^' ]+", tail()).group(0)
u = re.sub(r"\\+0(\d{3})", lambda x: chr(int(x.group(1), 8)), m)
r = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-D", "-", "-X", "POST", "-H", "x-goog-resumable: start", "-H", "x-upload-content-type: video/mp4", "-H", "x-upload-content-length: " + n, "-H", "Content-Length: 0", u], capture_output=True, text=True).stdout
loc = re.search(r"(?im)^location: *(\S+)", r)
if not loc: sys.exit(r[:300])
print(subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "PUT", "-T", f, loc.group(1)], capture_output=True, text=True).stdout)
