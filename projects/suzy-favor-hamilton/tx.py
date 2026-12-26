import json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("medium.en",device="cpu",compute_type="int8",cpu_threads=4)
def tx(f,out,prompt=None):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(x,word_timestamps=True,condition_on_previous_text=False,initial_prompt=prompt)
    o=[dict(s=x.start,e=x.end,text=x.text,words=[dict(w=w.word,s=round(float(w.start),2),e=round(float(w.end),2)) for w in x.words]) for x in s]
    json.dump(o,open(out,"w")); return o
if __name__=="__main__":
    for x in tx(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None): print(round(x["s"],1),x["text"])
