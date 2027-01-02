"""Mid-roll in at the frame nearest T. Picture in three pieces; sound is laid sample-exact from mix.wav so nothing drifts after the insert.
usage: insert_midroll.py IN.mp4 MIX.wav OUT.mp4 T"""
import sys, subprocess, numpy as np, os, tempfile
IN, MIX, OUT, T = sys.argv[1], sys.argv[2], sys.argv[3], round(float(sys.argv[4]) * 24) / 24
MR = "/home/user/YouTube-/projects/midroll/midroll_subscribe_join.mp4"; D = .35; NM = 557; ML = NM / 24; SR = 48000; W = tempfile.mkdtemp()
E = "-an -r 24 -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -threads 2".split()
n = round(T * 24)
ps = [subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y"] + c) for c in (
  ["-i", IN, "-frames:v", str(n), "-vf", f"fade=t=out:st={T-D}:d={D}"] + E + [W + "/a.mp4"],
  ["-i", MR, "-vf", f"fps=24,scale=1920:1080,setsar=1,fade=t=in:st=0:d={D},fade=t=out:st={ML-D}:d={D}", "-frames:v", str(NM)] + E + [W + "/m.mp4"],
  ["-i", IN, "-vf", f"trim=start_frame={n},setpts=PTS-STARTPTS,fade=t=in:st=0:d={D}"] + E + [W + "/b.mp4"])]
assert not any(p.wait() for p in ps)
open(W + "/l.txt", "w").write("".join(f"file '{W}/{x}.mp4'\n" for x in "amb"))
def pcm(p): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
x, m = pcm(MIX), pcm(MR); k = round(T * SR); L = round(ML * SR); m = np.concatenate([m, np.zeros((L, 2), np.float32)])[:L]; f = int(D * SR); r = np.linspace(0, 1, f)[:, None]
a, b = x[:k], x[k:]; a[-f:] *= r[::-1]; b[:int(.1 * SR)] *= np.linspace(0, 1, int(.1 * SR))[:, None]; m[:int(.2 * SR)] *= np.linspace(0, 1, int(.2 * SR))[:, None]; m[-f:] *= r[::-1]
y = np.concatenate([a, m, b]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", W + "/a.wav"], input=y.tobytes(), check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", W + "/l.txt", "-i", W + "/a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT], check=True)
print("T", T, "midroll", ML, "total", len(y) / SR)
