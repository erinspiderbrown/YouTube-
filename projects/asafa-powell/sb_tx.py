"""Segment-level transcripts (with word times) of soundbite windows, to pick whole-sentence cuts."""
import sys,subprocess,numpy as np,json
from faster_whisper import WhisperModel
R="/tmp/claude-0/s/851109951036/scratchpad/ap/raw"
m=WhisperModel('small',device='cpu',compute_type='int8')
W=[("rsg_fail",0,170),("rsg_974",0,227),("rsg_wr",0,55),("rsg_bolt",0,369),("francis09",0,136),
   ("hotones",500,620),("hotones",2385,2420),("pow_gatlin",720,840),("pow_gatlin",1270,1320),("pow_gatlin",1730,1770),
   ("pow_gay",740,810),("pow_gay",1400,1450),("pow_gay",3330,3390),
   ("francis_radio",0,200),("francis_radio",640,760),("francis_radio",1400,1430),("gleaner13",60,200)]
out={}
for c,a,b in W:
    pcm=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'{R}/{c}.mp4','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(x,language='en',word_timestamps=True,vad_filter=True)
    L=[]
    print("==",c,a,flush=True)
    for s in segs:
        print(f"[{a+s.start:7.2f}-{a+s.end:7.2f}] {s.text.strip()}",flush=True)
        L.append({"s":a+s.start,"e":a+s.end,"t":s.text.strip(),"w":[(w.word.strip(),round(a+w.start,2),round(a+w.end,2)) for w in s.words]})
    out[f"{c}@{a}"]=L
json.dump(out,open("/tmp/claude-0/s/851109951036/scratchpad/ap/sbw/segs.json","w"))
