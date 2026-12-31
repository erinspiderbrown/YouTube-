"""Word timings of the assembled VO, one part at a time (parallel) so no line is lost."""
import json,subprocess,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
P="/tmp/claude-0/s/166448735427/scratchpad/hogue/"; po=json.load(open(P+"parts_off.json")); L=sorted(po,key=po.get)
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",P+"vo_hg.mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
M=None
def job(i):
    global M
    if M is None:
        from faster_whisper import WhisperModel; M=WhisperModel("small.en",compute_type="int8",cpu_threads=1)
    a=max(0,po[L[i]]-.3); b=po[L[i+1]]-.3 if i+1<len(L) else len(x)/16000
    sg,_=M.transcribe(x[int(a*16000):int(b*16000)],word_timestamps=True,condition_on_previous_text=False,beam_size=5)
    return L[i],[{"w":w.word.strip(),"s":round(w.start+a,3),"e":round(w.end+a,3)} for s in sg for w in s.words]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(job,range(len(L))))
    json.dump([w for _,ws in r for w in ws],open(P+"words_vo.json","w"))
    for l,ws in r: print(l,round(ws[0]["s"],2)," ".join(w["w"] for w in ws))
