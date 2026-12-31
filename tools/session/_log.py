"""Presigned URLs from vidIQ / Higgsfield tool results are long: read them from this chat's own log instead of retyping them."""
import glob, os
def tail(n=6_000_000):
    f = max(glob.glob("/root/.claude/projects/*/*.jsonl"), key=os.path.getmtime)   # the running chat's log
    with open(f, "rb") as q:
        q.seek(max(0, os.path.getsize(f) - n)); return q.read().decode("utf8", "ignore")
