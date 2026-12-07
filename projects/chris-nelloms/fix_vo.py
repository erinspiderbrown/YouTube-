"""Cut repeat glitches in the processed Nelloms clone takes at measured silence (tools/safe_cuts.safe_point).
1a: doubled "Remember dat name" at the top + repeated last line; 7a: repeated "He just finished a two-hour trainin' run";
17a: repeated "So dat's what happened..." tail. Times are seconds in proc/ (after atempo 0.94 + match_rhythm)."""
import sys, subprocess, numpy as np
sys.path.insert(0, "/home/user/YouTube-/tools"); from safe_cuts import safe_point
D = "/tmp/claude-0/s/851109951036/scratchpad/nelloms/vo_pick"; SR = 44100
KEEP = {"1a": [(1.5, 13.95)], "7a": [(0, 3.82), (6.46, None)], "17a": [(0, 13.65)]}
for k, segs in KEEP.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{D}/proc/{k}.mp3", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
    out = []
    for a, b in segs:
        a = 0 if a == 0 else safe_point(x, SR, a, search=0.35)
        b = len(x) / SR if b is None else safe_point(x, SR, b, search=0.35)
        seg = x[int(a * SR):int(b * SR)].copy(); f = int(0.01 * SR)
        seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); out.append(seg)
        print(k, round(a, 2), round(b, 2))
    y = np.concatenate(out)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "256k", f"{D}/proc/{k}.mp3"], input=y.tobytes(), check=True)
