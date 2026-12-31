"""Map captions_vo.srt (raw VO time) onto the final timeline (soundbites inserted) -> captions.srt."""
import re, kw_build as B
B.TL()
def t2s(x): h, m, s = x.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
def s2t(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
cues = re.findall(r"\d+\n([\d:,]+) --> ([\d:,]+)\n(.*?)(?:\n\n|\Z)", open(f"{B.P}/captions_vo.srt").read(), re.S)
out = []
for a, b, txt in cues:
    a, b = t2s(a), t2s(b); b = min(b, a + 6.0)
    for s_ in B.SOUNDBITES:   # a cue that starts just before a split belongs after the soundbite
        if a < s_["t"] < a + 0.3: a = s_["t"] + 0.001
    fa = B.FT(a); fb = B.FT(b)
    for s in B.SOUNDBITES:
        if a < s["t"] < b: fb = B.FT(s["t"] - 0.001) if s["t"] - a > 0.3 else fb
    if fb - fa > 7: fb = fa + 6
    out.append((fa, fb, txt.strip()))
open(f"{B.P}/captions.srt", "w").write("".join(f"{i + 1}\n{s2t(a)} --> {s2t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(out)))
print(len(out), "cues; last", s2t(out[-1][1]))
