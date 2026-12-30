import sys,wave,json,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8',cpu_threads=2)
for n in sys.argv[1:]:
    w=wave.open(f'wav/{n}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    s,_=m.transcribe(a,word_timestamps=True)
    W=[[round(x.start,2),round(x.end,2),x.word.strip()] for g in s for x in g.words]
    json.dump(W,open(f'tr/{n}.json','w')); print(n,len(W),flush=True)
