"""Segment-level transcripts (with word times) of soundbite windows, to pick whole-sentence cuts."""
import sys,subprocess,numpy as np,json
from faster_whisper import WhisperModel
R="/tmp/claude-0/s/851109951036/scratchpad/bk/dl"
m=WhisperModel('small',device='cpu',compute_type='int8')
W=[("rsg_gatlin_mu",0,59),("prof88a",110,180),("rsg_devers",3350,3460),("rsg_devers",1330,1400),("ta_kersee",320,390),
   ("flojo92",0,100),("conte_jjk",0,45),("lr_mutrain",350,385),("lr_mutrain",540,575),("lr_bobby_syd",515,545),("lr_bobby_syd",810,870),
   ("lr_musplit",320,370),("lr_musplit",420,470),("lr_musplit",1235,1270),("lr_musplit",1285,1315),("citius_kersee",345,440),
   ("citius_sage",0,119),("pbs_jjk",0,241)]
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
json.dump(out,open("/tmp/claude-0/s/851109951036/scratchpad/bk/sbw/segs.json","w"))
