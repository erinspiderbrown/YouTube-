# extract ~windows around each soundbite and transcribe with word timings
import subprocess,sys
W={"S1":("bolt",3210,3265),"S2":("bolt",1615,1680),"S3":("wh",675,720),"S4":("wh",725,765),"S5":("pm",940,995),
"S6":("pm",1215,1260),"S7":("bolt",2470,2505),"S8":("pm",1050,1080),"S9":("bolt",2595,2625),"S10":("bolt",3970,4005),
"S11":("wh",1675,1715),"S12":("wh",3080,3125),"S13":("wh",850,895),"S14":("bolt",3245,3275),"S15":("pm",1315,1340),
"S16":("pm",2140,2165),"S17":("wh",2605,2630),"S18":("pm",2268,2295),"T93":("usa93",95,120)}
SRC={"bolt":"br_bolt_podcast","wh":"br_wharton_talk","pm":"br_promindset","usa93":"br_usa93"}
args=[]
for k,(s,a,b) in W.items():
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i",f"tr/{SRC[s]}.wav",f"sb/{k}.wav"],check=True)
    args+= [f"sb/{k}.wav",f"sb/{k}"]
subprocess.run(["python3","../../tools/transcribe.py"]+args)
