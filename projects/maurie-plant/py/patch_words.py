"""Find speech in the VO that the transcript skipped (>0.7 s of voice with no word on it) and transcribe just that spot."""
import json,subprocess,numpy as np
from faster_whisper import WhisperModel
J=json.load(open('words_vo.json')); W=[w for g in J for w in g['words']] if 'words' in J[0] else J
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","vo_mp.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
n=len(x)//1600; v=np.array([np.sqrt(np.mean(x[i*1600:(i+1)*1600]**2)) for i in range(n)])>.02
c=np.zeros(n,bool)
for w in W: c[max(0,int(w['s']*10)-3):int(w['e']*10)+4]=1
bad=v&~c; gaps=[]; i=0
while i<n:
    if bad[i]:
        j=i
        while j<n and (bad[j:j+6].any()): j+=1
        if bad[i:j].sum()>=5: gaps.append((i/10,j/10))
        i=j
    else: i+=1
print('gaps',gaps); m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=3) if gaps else None; new=[]
for a,b in gaps:
    a0,b0=max(0,a-.4),b+.4; s,_=m.transcribe(x[int(a0*16000):int(b0*16000)].copy(),word_timestamps=True)
    for g in s:
        for w in g.words:
            t0,t1=a0+w.start,a0+w.end
            if not any(k['s']<(t0+t1)/2<k['e'] for k in W): new.append(dict(w=w.word,s=round(t0,2),e=round(t1,2)))
print(' '.join(f"{w['w'].strip()}@{w['s']}" for w in new)); W=sorted(W+new,key=lambda w:w['s']); json.dump(W,open('words_vo.json','w'))
