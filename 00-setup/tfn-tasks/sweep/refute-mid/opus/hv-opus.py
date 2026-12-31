from fractions import Fraction as F
def safe(N,V,t): return all(min((w*t)%1,1-(w*t)%1)>=F(1,N) for w in V)
def farey(N):
    return sorted({F(a,b) for b in range(1,N+1) for a in range(0,b+1) if F(a,b)<=F(1,2)})
def comps(N,V):
    pts=sorted({F(N*k+s,N*v) for v in V for k in range(0,v+1) for s in (1,-1) if 0<=F(N*k+s,N*v)<=F(1,2)}|{F(0),F(1,2)})
    out=[]
    for a,b in zip(pts,pts[1:]):
        for p in (a,(a+b)/2,b):
            if safe(N,V,p): out.append(p)
    return out
for N,V in [(5,(2,3,4,7,10)),(5,(1,3,4,9,10)),(6,(1,4,6,7,10,11)),(7,(1,3,4,5,6,11,14)),(7,(2,6,8,10,13,14))]:
    Fs=farey(N); mids=[(a+b)/2 for a,b in zip(Fs,Fs[1:])]
    sp=comps(N,V); 
    print(N,V,'divisible',all(any(w%d==0 for w in V) for d in range(1,N+1)),'safe pts',(min(sp),max(sp)) if sp else None,'safe mids',[str(m) for m in mids if safe(N,V,m)])
