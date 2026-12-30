import sys,wave,numpy as np
from faster_whisper import WhisperModel
w=wave.open(sys.argv[1]);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('small.en',compute_type='int8')
s,_=m.transcribe(a,word_timestamps=True)
for x in s: print(round(x.start,2),round(x.end,2),x.text)
