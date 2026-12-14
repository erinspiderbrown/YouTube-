# soundbite picks: window-relative rough times -> snapped to whisper word bounds -> absolute source times (sb_picks.json)
import json
WIN={"S1":("br_bolt_podcast",3210),"S2":("br_bolt_podcast",1615),"S3":("br_wharton_talk",675),"S4":("br_wharton_talk",725),
"S5":("br_promindset",940),"S6":("br_promindset",1215),"S7":("br_bolt_podcast",2470),"S8":("br_promindset",1050),"S9":("br_bolt_podcast",2595),
"S10":("br_bolt_podcast",3970),"S11":("br_wharton_talk",1675),"S12":("br_wharton_talk",3080),"S13":("br_wharton_talk",850),"S14":("br_bolt_podcast",3245),
"S16":("br_promindset",2140),"S17":("br_wharton_talk",2605),"S18":("br_promindset",2268),"T93":("br_usa93",95)}
# (first word text, approx start, last word text, approx end)
PK={"S1":("But",13.2,"edge",24.1),"S2":("And",15.7,"amazing",33.9),"S3":("in",1.5,"mine",29.8),"S4":("they",1.2,"attention",35.7),
"S5":("Well",7.7,"clean",17.7),"S6":("Is",4.6,"sample",26.3),"S7":("And",19.7,"sample",34.3),"S8":("I",7.2,"findings",19.9),
"S9":("There's",12.1,"prosecutor",22.5),"S10":("When",6.4,"God",22.2),"S11":("He",8.3,"anyway",33.6),"S12":("And",18.8,"drugs",44.4),
"S13":("In",10.0,"years",19.3),"S14":("I",11.8,"house",18.7),"S16":("After",3.2,"name",11.9),"S17":("I",5.2,"justice",12.1),
"S18":("And",9.1,"time",16.5),"T93":("This",13.2,"life",23.8)}
out={}
for k,(a_w,a,b_w,b) in PK.items():
    words=json.load(open(f"sb/{k}.json")); ws=[{"word":w["w"],"start":w["s"],"end":w["e"]} for seg in words for w in seg["words"]]
    def txt(w): return w.get("word",w.get("text","")).strip().strip(",.?!").lower()
    s=min(ws,key=lambda w:abs(w["start"]-a)+(0 if txt(w)==a_w.lower() else 3))
    e=min(ws,key=lambda w:abs(w["end"]-b)+(0 if txt(w)==b_w.lower() else 3))
    src,off=WIN[k]; out[k]={"src":src,"a":round(off+s["start"],2),"b":round(off+e["end"],2),"text":" ".join(w.get("word",w.get("text","")).strip() for w in ws if s["start"]<=w["start"]<=e["start"])}
    print(k,out[k]["a"],out[k]["b"],round(out[k]["b"]-out[k]["a"],1),"|",out[k]["text"][:90],"...",out[k]["text"][-40:])
json.dump(out,open("sb_picks.json","w"),indent=1)
print("total",round(sum(v["b"]-v["a"] for v in out.values()),1))
