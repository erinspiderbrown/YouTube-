"""Measure the first vowel (F1/F2) of a name in clone takes, to check pronunciation (e.g. Tara = Tah-ruh: F2 ~1100-1350; Tera: F2 1600+).
usage: python3 tools/name_vowel_check.py TAKE.mp3 ...  (edit the regex for other names)"""
import sys,subprocess,numpy as np,parselmouth,re
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8')
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for f in sys.argv[1:]:
  a=load(f); segs,_=m.transcribe(a,beam_size=5,word_timestamps=True)
  ws=[w for s in segs for w in s.words]
  # Tara is word before "Davis"/"an"/"a"/"owner" or after "Same"/"and" ; find by pattern
  idx=None
  for i,w in enumerate(ws):
    t=w.word.strip().lower().strip('.,')
    if re.match(r'^(ta|te|to|tar|ter)',t) and t not in ('to','the','told','times','track','teams') : idx=i;break
  if idx is None: print(f,'no word',[w.word for w in ws][:30]);continue
  w=ws[idx]; snd=parselmouth.Sound(a.astype(np.float64),16000)
  fm=snd.to_formant_burg(max_number_of_formants=5,maximum_formant=5000)
  st=w.start+0.07; en=w.start+0.07+(w.end-w.start)*0.35
  F1=[fm.get_value_at_time(1,t) for t in np.arange(st,en,0.005)];F2=[fm.get_value_at_time(2,t) for t in np.arange(st,en,0.005)]
  print(f"{f:28s} '{w.word.strip()}' {w.start:.2f}-{w.end:.2f}  F1={np.nanmedian(F1):.0f} F2={np.nanmedian(F2):.0f}")
