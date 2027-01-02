import numpy as np,json,os
from faster_whisper import WhisperModel
R='/tmp/claude-0/s/166448735427/scratchpad/nasra/render/'
a=np.fromfile(R+'mix16.f32',np.float32); m=WhisperModel('small.en',compute_type='int8',cpu_threads=2); W=[]
for k in range(0,len(a),16000*60):
    s,_=m.transcribe(a[max(0,k-32000):k+16000*62],word_timestamps=True,condition_on_previous_text=False)
    o=max(0,k-32000)/16000
    for g in s:
        for w in g.words:
            t=w.start+o
            if k/16000<=t<k/16000+60: W.append([w.word.strip(),round(t,2),round(w.end+o,2)])
    json.dump(W,open(R+'mix_words.json','w')); print(k/16000,len(W),flush=True)
print('DONE')
