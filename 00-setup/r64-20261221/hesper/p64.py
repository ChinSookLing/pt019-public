from fractions import Fraction as F
from itertools import combinations
from math import gcd, floor, ceil
from functools import reduce
import sys
def nm(x): x=x%1; return min(x,1-x)
def check(V):
    N=len(V)+1; th=F(1,N)
    E=[v//2 for v in V if v%2==0]; O=[v for v in V if v%2]
    if not E or not O: return None
    m=len(E); hth=F(1,m+1)
    pts={F(0),F(1)}
    for e in E:
        for j in range(0,e+1):
            for c in (th,hth):
                for p in (F(j,e)-c/e,F(j,e)+c/e):
                    if 0<=p<=1: pts.add(p)
    for u in O:
        for k in range(-1,u+2):
            for p in (F(k,u)-2*th/u,F(k,u)+2*th/u):
                if 0<=p<=1: pts.add(p)
    pts=sorted(pts); samp=[]
    for a,b in zip(pts,pts[1:]): samp+= [a,(a+b)/2]
    samp.append(pts[-1])
    def inS(x): return all(nm(e*x)>=th for e in E)
    def inH(x): return all(nm(e*x)>=hth for e in E)
    def blocked(x,eps): return any(abs(u*x-k)<2*th for u in O for k in range(floor(u*x)-1,floor(u*x)+3) if k%2==eps)
    # components of S along samples
    comps=[];cur=None
    for x in samp:
        if inS(x):
            if cur is None: cur=[False,False]
            if inH(x): cur[0]=True
            if not(blocked(x,0) and blocked(x,1)): cur[1]=True
        else:
            if cur is not None: comps.append(cur); cur=None
    if cur is not None: comps.append(cur)
    anyH=any(c[0] for c in comps); p64=any(c[0] and c[1] for c in comps); en=any(c[1] for c in comps)
    return anyH,p64,en
res={}
for N,M in [(5,22),(6,16),(7,13),(8,12)]:
    bad=[];cnt=0
    for V in combinations(range(1,M+1),N-1):
        if reduce(gcd,V)!=1: continue
        r=check(V)
        if r is None: continue
        cnt+=1
        if not r[0] or not r[1] or not r[2]: bad.append((V,r))
    print(N,M,cnt,"P64 fails",len(bad),bad[:5]); sys.stdout.flush()
