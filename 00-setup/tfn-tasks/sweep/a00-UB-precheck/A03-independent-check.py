from fractions import Fraction as F
import sys
def safe_set(V,th):
    # intervals in [0,1] where all d_v(x)>=th, exact
    pts={F(0),F(1)}
    for v in V:
        for k in range(v+1):
            for e in (k-th,k+th):
                x=e/v
                if 0<=x<=1: pts.add(x)
    P=sorted(pts)
    d=lambda v,x: min((v*x)%1,1-(v*x)%1)
    ok=lambda x: all(d(v,x)>=th for v in V)
    iv=[]
    for a,b in zip(P,P[1:]):
        m=(a+b)/2
        if ok(m):
            if iv and iv[-1][1]==a: iv[-1][1]=b
            else: iv.append([a,b])
    # isolated points
    for p in P:
        if ok(p) and not any(a<=p<=b for a,b in iv): iv.append([p,p])
    return sorted(iv)
def mask(W):
    N=len(W)+1; th=F(1,N); res=[]
    d=lambda v,x: min((v*x)%1,1-(v*x)%1)
    for i,b in enumerate(W):
        Fr=W[:i]+W[i+1:]
        strong=safe_set(Fr,F(1,N-1)); weak=safe_set(Fr,th)
        good=False
        for p,q in strong:
            l,r=next((a,c) for a,c in weak if a<=p and q<=c)
            x=min(q,max(p,(l+r)/2)); rr=min(x-l,r-x)
            if d(b,x)+b*rr>=th: good=True;break
        res.append(good)
    return [i+1 for i,g in enumerate(res) if g]
for W in ([1,2,3,4,5,6,7],[1,2,3,4,5,6,21],[1,4,5,6,7,11,16],[1,2,3,4,5,6,8],[2,3,5,7,11,13,17]):
    print(W,mask(W))
