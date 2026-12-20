import math, itertools
def clamp(v, lo, hi): return max(lo, min(hi, v))
def chunks(seq, n):
    seq=list(seq)
    for i in range(0, len(seq), n): yield seq[i:i+n]
def pairwise(seq): return zip(seq, seq[1:])
def safe_div(a,b,default=0.0): return a/b if b else default
def pct(part, whole): return round(100*safe_div(part,whole),2)
def minutes_to_hhmm(m):
    m=int(round(m))% (24*60); return f"{m//60:02d}:{m%60:02d}"
def hhmm_to_minutes(s):
    h,mi=s.split(":"); return int(h)*60+int(mi)
def dedupe_preserve(seq):
    seen=set(); out=[]
    for x in seq:
        if x not in seen: seen.add(x); out.append(x)
    return out
