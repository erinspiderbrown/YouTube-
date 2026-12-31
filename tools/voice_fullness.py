"""Voice fullness check (user, 4 Dec 2026, Yaseen redo: the clone was "too laid back ... damn near moaning and whispering. Talk regular").
Measures how full/regular a voice is against the user's OWN recordings (Boling, Hunter, Quincy reads):
  hnr   = harmonics-to-noise ratio in dB (breathy/whispery voice -> low HNR)
  f0    = median pitch (Hz) and f0sd = pitch spread in semitones (flat/moany -> narrow or droopy)
  long  = share of voiced stretches longer than 0.45 s (drawn-out "moan" vowels)
usage: python3 voice_fullness.py FILE [FILE ...]   (prints the user's reference numbers first)"""
import sys, os, subprocess, tempfile, numpy as np, parselmouth

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "projects")
USER = [f"{P}/matthew-boling/boling_voiceover_user_v2.mp3", f"{P}/drew-hunter/vo_clean.mp3", f"{P}/quincy-wilson/vo_quincy.mp3"]


def feats(f, secs=90):
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-t", str(secs), "-ac", "1", "-ar", "22050", t.name], check=True)
        s = parselmouth.Sound(t.name)
    hnr = s.to_harmonicity_cc(0.01, 75, 0.1, 1.0).values[0]; hnr = hnr[hnr > -100]
    pitch = s.to_pitch(0.01, 75, 400).selected_array["frequency"]; v = pitch[pitch > 0]
    st = 12 * np.log2(v / np.median(v))
    runs, n = [], 0
    for p in pitch:
        if p > 0: n += 1
        elif n: runs.append(n); n = 0
    runs = np.array(runs) * 0.01
    return dict(hnr=float(np.median(hnr)), f0=float(np.median(v)), f0sd=float(st.std()), long=float((runs > 0.45).mean()) if len(runs) else 0)


def show(name, d):
    print(f"{name:42s} hnr {d['hnr']:5.1f} dB  f0 {d['f0']:5.0f} Hz  spread {d['f0sd']:4.2f} st  long-vowels {d['long']*100:4.1f}%", flush=True)


if __name__ == "__main__":
    ref = [feats(f) for f in USER if os.path.exists(f)]
    show("USER OWN READS (mean)", {k: np.mean([r[k] for r in ref]) for k in ref[0]})
    for f in sys.argv[1:]: show(os.path.basename(f)[:42], feats(f))
