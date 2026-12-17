"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    threshold=number(d["min_coverage"],0,1)
    def span(r):
        a=integer(r["start_ms"],0); b=integer(r["end_ms"],a+1)
        return a,b
    shots=[]
    for s in sequence(d["shots"]):
        a,b=span(s); shots.append((a,b,set(label(x) for x in sequence(s["concepts"]))))
    total=covered=0; issues=[]; previous=0
    for i,n in enumerate(sequence(d["narration"])):
        a,b=span(n); concept=label(n["concept"])
        if a<previous: raise ValueError("overlapping narration")
        previous=b; total+=b-a
        parts=sorted((max(a,x),min(b,y)) for x,y,c in shots if concept in c and x<b and y>a)
        end=a; count=0
        for x,y in parts:
            if y>end:
                count+=y-max(x,end); end=y
        covered+=count
        if count/(b-a)<threshold: issues.append(i)
    if not total: raise ValueError("empty narration")
    return {"needs_review":bool(issues),"coverage":covered/total,"uncovered_segments":issues}
