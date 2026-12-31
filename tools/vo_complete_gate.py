#!/usr/bin/env python3
"""VO COMPLETENESS GATE (mandatory before every upload; user, 18 Dec 2026, Athlos: "the narration of my voice reading
the script keeps cutting out early ... it's cutting out me and going on the next scene ... don't let it happen again").

Two causes it catches:
  1. A clone take that never said the end of its line (eleven_v4 repeated a sentence instead), or a KEEP/trim range
     that cut real words. Checking only "no repeats" missed this: Athlos 1a lost "Ain't none of dat happen" and 5b
     lost "to commit".
  2. A voiceover split (soundbite insert, part cut, fade) that lands on a word.

usage:
  vo_complete_gate.py takes PARTS.json TAKE_DIR            # per part: TAKE_DIR/<label>.(mp3|wav) must say its whole line
  vo_complete_gate.py stem PARTS.json VO_STEM.wav           # the final narration stem says every script word, in order
  add --cuts to the stem mode to also check every place the stem drops to silence: the 120 ms before the silence must
  already be quiet (no word chopped off).
Exit 0 = PASS, 1 = FAIL (lists every missing word run with its part label).
"""
import sys, os, re, json, subprocess, difflib
import numpy as np

EQ = {"da": "the", "dat": "that", "dats": "thats", "dey": "they", "dem": "them", "dis": "this", "wit": "with", "dese": "these",
      "den": "then", "bout": "about", "em": "them", "cuz": "cause", "cause": "cause", "ima": "ima", "lil": "little", "gon": "gonna",
      "dere": "there", "nothin": "nothing", "somethin": "something", "tryna": "trying", "member": "remember", "til": "until",
      "aint": "aint", "im": "ima", "gonna": "gonna", "yall": "yall", "ya": "you", "kinya": "kenya", "kinyan": "kenyan"}
SKIP = set("percent dollars dollar and a the uh um".split())   # whisper writes "%", "$", drops/merges these

def norm(s):
    s = re.sub(r"\[[^\]]*\]", " ", s)            # audio tags
    s = s.replace("-", " ").replace("$", " ").replace("%", " ")
    s = re.sub(r"\b(outta|outa)\b", "out of", s, flags=re.I)   # dialect spelling vs whisper "out of"
    out = []
    for x in s.split():
        t = re.sub(r"[^a-z0-9]", "", x.lower())
        if not t: continue
        if t.endswith("in") and len(t) >= 4 and t not in ("main", "again", "rain", "pain", "gain", "coin", "join", "skin", "chin", "thin", "spin", "twin", "grin", "akin") and t not in ("begin", "within", "olympian", "austin", "kevin", "martin", "justin", "robin", "latin", "cousin", "basin", "cabin", "satin", "raisin", "origin", "margin", "marlin", "toxin", "vitamin", "admin", "dublin", "berlin", "medalin"):
            t += "g"
        t = EQ.get(t, t)
        out.append(t)
    # spelled acronyms: script "U S A T F" / "N B C" vs whisper "USATF" / "NBC": merge runs of 2+ single letters
    merged, run = [], []
    for t in out + [None]:
        if t is not None and len(t) == 1 and t.isalpha(): run.append(t); continue
        if len(run) >= 2: merged.append("".join(run))
        else: merged.extend(run)
        run = []
        if t is not None: merged.append(t)
    return merged

NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion point oh third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth twentieth".split())
def numeric(tok): return bool(re.fullmatch(r"[0-9]+(st|nd|rd|th|s|k|m)?", tok)) or tok in NUMW

def in_order(run, hay):
    k = 0
    for t in hay:
        if k < len(run) and t == run[k]: k += 1
    return k == len(run)

_M = None
def transcribe(path):
    global _M
    from faster_whisper import WhisperModel
    if _M is None: _M = WhisperModel("small.en", device="cpu", compute_type="int8")
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    segs, _ = _M.transcribe(x, word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    words = [w for s in segs for w in s.words]
    return x, words

def missing(script_tokens, heard_tokens):
    """Runs of script words that are not heard. Numbers are compared loosely (whisper writes 60,000 / sixty thousand)."""
    bad = []
    sm = difflib.SequenceMatcher(None, script_tokens, heard_tokens, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ("delete", "replace"):
            run = [t for t in script_tokens[i1:i2] if t not in SKIP and not numeric(t)]
            if op == "replace":
                got = [t for t in heard_tokens[j1:j2] if t not in SKIP and not numeric(t)]
                if len(run) <= len(got) + 1: continue   # a misheard word or two, not a missing phrase
            if run and not in_order(run, heard_tokens[max(0, j1 - 12):j2 + 12]): bad.append((i1, " ".join(script_tokens[i1:i2])))
    return bad

def tail_ok(script_tokens, heard_tokens):
    """The last 3 real words of the line must be the last real words heard (catches a line that stops early)."""
    s = [t for t in script_tokens if t not in SKIP and not numeric(t)][-3:]
    h = [t for t in heard_tokens if t not in SKIP and not numeric(t)]
    return all(t in h[-6:] for t in s)

def main():
    a = sys.argv[1:]
    if len(a) < 3: print(__doc__); sys.exit(2)
    mode, parts_f, target = a[0], a[1], a[2]; cuts = "--cuts" in a
    P = json.load(open(parts_f))
    fails = 0
    if mode == "takes":
        for lab, text in P.items():
            f = next((os.path.join(target, lab + e) for e in (".mp3", ".wav") if os.path.exists(os.path.join(target, lab + e))), None)
            if not f: print(f"  {lab}: no take file"); fails += 1; continue
            _, w = transcribe(f); s, h = norm(text), norm(" ".join(x.word for x in w))
            bad = missing(s, h); tl = tail_ok(s, h)
            if bad or not tl:
                fails += 1
                print(f"  FAIL {lab}: " + ("; ".join(f"missing '{m}'" for _, m in bad) or "") + ("" if tl else f"  (line does not end on '{' '.join(s[-3:])}')"))
            else: print(f"  ok   {lab}")
    elif mode == "stem":
        x, w = transcribe(target); _XC = None
        s_all, lab_at = [], []
        for lab, text in P.items():
            t = norm(text); s_all += t; lab_at += [lab] * len(t)
        h, ht = [], []   # heard tokens and their times
        for x_ in w:
            for t in norm(x_.word): h.append(t); ht.append(x_.start)
        for i, m in missing(s_all, h):
            # whisper sometimes skips a phrase in a long file: re-listen to just that stretch before failing it
            sm = difflib.SequenceMatcher(None, s_all, h, autojunk=False)
            j = next((b.b + (i - b.a) for b in sm.get_matching_blocks() if b.a <= i < b.a + b.size), None)
            if j is None:
                prev = [b for b in sm.get_matching_blocks() if b.a + b.size <= i and b.size]
                j = (prev[-1].b + prev[-1].size - 1) if prev else 0
            run = [t for t in m.split() if t not in SKIP and not numeric(t)]
            win = max(16.0, 12.0 + 0.55 * len(m.split()))   # long lines need a longer re-listen window
            t0 = max(0.0, ht[min(j, len(ht) - 1)] - 6); heard = []
            # soundbite gaps in the VO stem are digital silence, often longer than the window (Kersee 6g: 23 s):
            # re-listen to the stem with those stretches (>0.5 s at < -80 dB) squeezed out, so the window reaches the resumed line
            if _XC is None:
                q = np.abs(x) < 1e-4; keep = np.ones(len(x), bool); k = 0
                while k < len(x):
                    if q[k]:
                        e = k
                        while e < len(x) and q[e]: e += 1
                        if e - k > 8000: keep[k + 800:e - 800] = False
                        k = e
                    else: k += 1
                _XC = (x[keep], np.cumsum(keep))
            xc, cm = _XC; c0 = int(cm[min(int(t0 * 16000), len(cm) - 1)])
            for off in (0.0, 3.0, 6.0):   # whisper sometimes gives up on one window (hears 3 words, Trackflation 6b): try 3 starts
                seg = xc[c0 + int(off * 16000):c0 + int((off + win) * 16000)]
                sg, _ = _M.transcribe(seg, word_timestamps=False, vad_filter=False, condition_on_previous_text=False)
                heard = norm(" ".join(s_.text for s_ in sg))
                if in_order(run, heard): break
            if in_order(run, heard): continue
            # a long line (12+ words) heard whole except ONE misheard word (rest/best) is not a missing phrase
            lcs = sum(b.size for b in difflib.SequenceMatcher(None, run, heard, autojunk=False).get_matching_blocks())
            if len(run) >= 12 and lcs >= len(run) - 1: print(f"  ok   part {lab_at[i]}: heard on re-listen ({lcs}/{len(run)} words)"); continue
            fails += 1; print(f"  FAIL part {lab_at[i]}: missing '{m}' (near {t0 + 6:.1f}s)")
        if cuts:   # every drop to digital silence must start in silence, not mid-word
            sr = 16000; H = 160
            e = 20 * np.log10(np.sqrt((x[:len(x) // H * H].reshape(-1, H) ** 2).mean(1)) + 1e-9)
            silent = e < -60
            k = 0
            while k < len(silent):
                if silent[k] and k > 12 and not silent[k - 1]:
                    j = k
                    while j < len(silent) and silent[j]: j += 1
                    if j - k >= 30 and e[k - 2:k].max() > -34:   # a >=0.3 s hole entered while the voice is still sounding (no fade)
                        fails += 1; print(f"  FAIL chopped word before silence at {k * H / sr:7.2f}s (level {e[k - 2:k].max():.0f} dB)")
                    k = j
                else: k += 1
    print(("PASS" if not fails else "FAIL") + f": {fails} problem(s)")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
