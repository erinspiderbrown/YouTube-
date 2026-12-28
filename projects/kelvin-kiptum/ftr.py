import json,re
from faster_whisper import WhisperModel
import subprocess,numpy as np
X=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','render/mix.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel("base.en",compute_type="int8",cpu_threads=2)
s,_=m.transcribe(X,word_timestamps=True,condition_on_previous_text=False)
W=[(w.word.strip(),round(w.start,2),round(w.end,2)) for x in s for w in x.words]
json.dump(W,open("final_words.json","w"))
w=[re.sub(r"[^a-z0-9']","",a[0].lower()) for a in W]
for n in range(1,7):
    for i in range(len(w)-2*n+1):
        if w[i:i+n]==w[i+n:i+2*n] and any(w[i:i+n]): print("STUTTER",n,w[i:i+n],W[i][1])
from collections import defaultdict
d=defaultdict(list)
for i in range(len(w)-5): d[tuple(w[i:i+6])].append(W[i][1])
for k,v in d.items():
    if len(v)>1: print("REPEAT",k,v)
print("words",len(w),"last",W[-1])
