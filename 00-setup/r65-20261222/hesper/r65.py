import itertools, numpy as np
from fractions import Fraction as F
from sympy import Matrix
from math import gcd
from functools import reduce
def nm(x): x=x%1; return min(x,1-x)
def rels(v,H):
    n=len(v); out=[]
    for h in itertools.product(range(-H,H+1),repeat=n):
        if any(h) and sum(a*b for a,b in zip(h,v))==0:
            f=next(x for x in h if x); 
            if f>0: out.append(h)
    out.sort(key=lambda h:(max(map(abs,h)),h)); return out
def pickA(v,H):
    A=[];
    for h in rels(v,H):
        if Matrix(A+[list(h)]).rank()>len(A): A.append(list(h))
        if len(A)==len(v)-2: return A
    return None
def wvec(v,A):
    ns=Matrix(A).nullspace(); vv=Matrix(v)
    for b in ns:
        if Matrix.hstack(vv,b).rank()==2: u=b;break
    den=reduce(lambda a,b:a*b//gcd(a,b),[x.q for x in u]); u=[int(x*den) for x in u]
    g=reduce(gcd,u); u=[x//g for x in u]
    for m in range(200,0,-1):
        for a in range(m):
            if all((ui+a*vi)%m==0 for ui,vi in zip(u,v)): return [(ui+a*vi)//m for ui,vi in zip(u,v)]
def test(v,N,H):
    A=pickA(v,H); 
    if A is None: return 'no A at H'
    w=wvec(v,A); n=len(v); best=None
    S=np.arange(1,400000)/400000.0
    for i,j in itertools.combinations(range(n),2):
        P=v[i]+v[j]; Q=w[i]+w[j]; q=[Q*v[h]-P*w[h] for h in range(n)]
        if 0 in q: continue
        L=max(map(abs,q))/P; r=len(set(map(abs,q)))
        d=np.min([np.abs((S*abs(x)+.5)%1-.5) for x in set(map(abs,q))],axis=0)
        ps=np.abs((S*P+.5)%1-.5)
        val=d-L*ps-1/N; k=int(np.argmax(val))
        rec=(round(val[k],5),(i,j),P,Q,r,round(L,3),S[k], d[k]>=1/(r+1)-1e-12)
        if best is None or rec[0]>best[0]: best=rec
    return A,w,best
for v,N,H in [((1,2,3,4,5,6,7),8,1),((1,3,4,10),5,3),((3,4,15,27),5,4),((1,2,4,5,6,7),7,2),((1,2,3,5,6,7,8,9,30),10,2)]:
    print(v,N,test(v,N,H),flush=True)
