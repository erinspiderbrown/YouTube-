"""Kastenberger VO (voice C). Every take PASSED tools/accent_gate.py. eleven_v4 sometimes says a sentence twice:
keep.py lists raw-time ranges of one clean read; each edge moved into measured silence (safe_point).
Then match_rhythm (no slow-down: user picked regular speed, 13 Dec 2026) -> scratchpad/ks/proc/<lab>.mp3"""
import sys,subprocess,json,os,numpy as np
sys.path.insert(0,"/home/user/YouTube-/tools"); from safe_cuts import safe_point
S="/tmp/claude-0/s/851109951036/scratchpad/ks"; os.makedirs(f"{S}/proc",exist_ok=True)
V=json.load(open("/home/user/YouTube-/projects/johann-kastenberger/vo_picks.json"))
for lab in (sys.argv[1:] or V):
    subprocess.run(["python3","/home/user/YouTube-/tools/match_rhythm.py",f"{S}/kept/{lab}.mp3",f"{S}/proc/{lab}.mp3"],check=True,capture_output=True)
print(len(os.listdir(f"{S}/proc")))
