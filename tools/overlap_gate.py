#!/usr/bin/env python3
"""OVERLAP GATE (mandatory before every render is posted; user, 16 Dec 2026: "The narration is talking over videos").

Compares the narration stem with the picture/clip-audio stem and fails if the narrator is talking while a clip's own
audio (interview, news, race call) is clearly audible. Also runs on the FINAL mix against the narration stem.

usage: overlap_gate.py VO_STEM.wav CLIP_AUDIO_STEM.wav [--max-total 1.0]
  exit 0 = PASS, exit 1 = FAIL (prints every overlap with timestamps).
Thresholds: narration above -35 dBFS and clip audio above -32 dBFS in the same 0.1 s frames, for at least 0.3 s.
A FAIL blocks the upload: fix the edit (gaps, ducking, mute the clip under VO) and re-run until PASS.
"""
import sys, subprocess, numpy as np, argparse
ap = argparse.ArgumentParser(); ap.add_argument("vo"); ap.add_argument("clip"); ap.add_argument("--max-total", type=float, default=1.0)
ap.add_argument("--vo-db", type=float, default=-35); ap.add_argument("--clip-db", type=float, default=-32)
a = ap.parse_args()
def load(p):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32)
vo, clip = load(a.vo), load(a.clip); n = min(len(vo), len(clip)); vo, clip = vo[:n], clip[:n]
H = 1600
def rms(x): m = len(x) // H; return 20 * np.log10(np.sqrt((x[:m * H].reshape(m, H) ** 2).mean(1)) + 1e-9)
rv, rc = rms(vo), rms(clip); both = (rv > a.vo_db) & (rc > a.clip_db)
ev, i = [], 0
while i < len(both):
    if both[i]:
        j = i
        while j < len(both) and (both[j] or both[j:j + 3].any()): j += 1
        if j - i >= 3: ev.append((i / 10, j / 10, rc[i:j].max()))
        i = j
    else: i += 1
tot = sum(e - s for s, e, _ in ev)
for s, e, p in ev: print(f"  OVERLAP {int(s // 60)}:{s % 60:05.2f}-{int(e // 60)}:{e % 60:05.2f} ({e - s:.1f} s, clip {p:.0f} dB)")
ok = tot <= a.max_total
print(f"{'PASS' if ok else 'FAIL'}: {len(ev)} overlaps, {tot:.1f} s of narration over clip audio (max {a.max_total} s)")
sys.exit(0 if ok else 1)
