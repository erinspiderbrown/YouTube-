"""ACCENT GATE for clone-voice takes (user, 3 Dec 2026: the Connor Bond part of the Aussie heckle cartoon "randomly
started talking in an Australian accent ... never let that happen again").
Every clone-voice take must PASS this gate before it goes into any build. No exceptions, no "best of a bad lot".
Checks per take:
  1. Accent ID (speechbrain CommonAccent ECAPA, 16 English accents) on the whole take -> must be 'us'.
  2. Accent ID on every 5 s window (2.5 s hop) -> no window may be classed as a non-US accent
     (australia, england, newzealand, scotland, ireland, africa, ...) with score >= 0.40.
  3. Speaker similarity to the user's approved VOs (same embedding as voice_sim2.py): mean >= 0.825, min window >= 0.78.
The flagged Bond take scored: whole-file 'australia' 0.56, sim mean 0.812 / min 0.750 -> FAIL on all three.
Run it on the RAW ElevenLabs takes, before atempo/match_rhythm/loudnorm: processing lowers the similarity score
(the approved parts drop ~0.03 mean), and music in a final mix lowers it further, so only the accent windows mean
anything on processed audio.
usage: python3 accent_gate.py TAKE.mp3 [TAKE2 ...]     exit code 1 if any take fails."""
import sys, os, subprocess, numpy as np, torch
from speechbrain.inference.classifiers import EncoderClassifier
from speechbrain.inference.speaker import EncoderClassifier as Spk

HERE = os.path.dirname(os.path.abspath(__file__))
acc = EncoderClassifier.from_hparams(source="Jzuluaga/accent-id-commonaccent_ecapa", savedir=os.path.join(HERE, "accent_id"))
spk = Spk.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir=os.path.join(HERE, "sb_spk"))
# Reference = the CURRENT approved voice (user, 5 Dec 2026, Kalen Walker: "Switch reference"). "Erin Brown Real"
# (ytB8ZMjXry6NxKh7GC5Q) since the Yaseen v2 redo the user approved and posted: ref_ebreal_emb.npy is built from
# projects/yaseen-abdalla/vo_yas_v2.mp3 (processed audio, so slightly conservative). The old A3b reference
# (Kejelcha/Lyles/Dare/Cooper, voice uBqz...) scored the approved Yaseen VO itself at only 0.801. Thresholds unchanged.
# GATE_REF=old selects the old reference (for the old A3b voice only).
REF = np.load(os.path.join(HERE, "ref_approved_emb.npy" if os.environ.get("GATE_REF") == "old" else "ref_ebreal_emb.npy"))
SR = 16000


def load(f):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32)


def accent(x):
    with torch.no_grad(): o = acc.classify_batch(torch.tensor(x).unsqueeze(0))
    return o[3][0], float(o[1][0])


def sim(x):
    with torch.no_grad(): e = spk.encode_batch(torch.tensor(x).unsqueeze(0))[0, 0].numpy()
    return float(e / np.linalg.norm(e) @ REF)


def windows(x, w, hop):
    n, h = int(w * SR), int(hop * SR)
    for i in range(0, max(1, len(x) - n + 1), h):
        s = x[i:i + n]
        if np.sqrt((s ** 2).mean()) > 0.01: yield i / SR, s


def gate(f):
    x = load(f); why = []
    lab, sc = accent(x)
    if lab != "us": why.append(f"whole take classed '{lab}' ({sc:.2f})")
    for t, s in windows(x, 5.0, 2.5):
        l, c = accent(s)
        if l != "us" and c >= 0.40: why.append(f"{t:.0f}s '{l}' ({c:.2f})")
    ss = [sim(s) for _, s in windows(x, 4.0, 2.0)]
    if np.mean(ss) < 0.825: why.append(f"voice sim mean {np.mean(ss):.3f} < 0.825")
    if np.min(ss) < 0.78: why.append(f"voice sim min {np.min(ss):.3f} < 0.78")
    print(f"{'PASS' if not why else 'FAIL'}  {os.path.basename(f)}  accent={lab} {sc:.2f}  sim={np.mean(ss):.3f}/{np.min(ss):.3f}"
          + ("" if not why else "  <- " + "; ".join(why)), flush=True)
    return not why


if __name__ == "__main__":
    ok = [gate(f) for f in sys.argv[1:]]
    sys.exit(0 if all(ok) else 1)
