import sys,subprocess,numpy as np,json
from faster_whisper import WhisperModel
R="/tmp/claude-0/s/851109951036/scratchpad/trackflation/raw"
m=WhisperModel('small',device='cpu',compute_type='int8')
W=[("ryun_hs_mile",225,252),("arcadia_3200_hd",404,424),("quincy_4410_runnnsphere",58,100),("old_vs_super_spikes",22,36),
   ("quincy_wjla",90,125),("quincy_wjla",178,206),("quincy_heckle_nbno",0,8),("joelee_pressure",60,100),("asinga_2048_citius",310,326)]
out={}
for c,a,b in W:
    pcm=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'{R}/{c}.mp4','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(x,language='en',word_timestamps=True)
    ws=[(w.word.strip(),round(a+w.start,2),round(a+w.end,2)) for s in segs for w in s.words]
    out[f"{c}@{a}"]=ws
    print("==",c,a); print(" ".join(f"{w}[{s}-{e}]" for w,s,e in ws),flush=True)
json.dump(out,open("/tmp/claude-0/s/851109951036/scratchpad/trackflation/sbw/words.json","w"))
