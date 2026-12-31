"""精确分量：S_s(C) 按整数格 I_s(j) 求交（KEY-1 §6.1 口径，闭区间）。"""
from fractions import Fraction as F
from math import gcd, floor
from itertools import product
def fd(x): x%=1; return min(x,1-x)
def comps(C,s):
    """(0,1) 内 {t: ∀w∈C ‖wt‖≥1/s} 的全部闭分量（单点也算），升序。按全部禁弧端点切分，逐点逐段精确判。"""
    pts=sorted({F(s*k+e,s*w) for w in C for k in range(w+1) for e in (1,-1)}|{F(0),F(1)})
    pts=[p for p in pts if 0<=p<=1]
    ok=lambda t: all(fd(w*t)>=F(1,s) for w in C)
    pieces=[]
    for i,p in enumerate(pts):
        if 0<p<1 and ok(p): pieces.append((p,p))
        if i+1<len(pts) and ok((p+pts[i+1])/2): pieces.append((p,pts[i+1]))
    res=[]
    for a,b in pieces:
        if res and res[-1][1]>=a: res[-1]=(res[-1][0],max(b,res[-1][1]))
        else: res.append((a,b))
    return res
def sealed(comp,b,N):
    """b 封住闭分量 [l,r]：存在整数 k，k−1/N < bl ≤ br < k+1/N（KEY-1 §2）。"""
    l,r=comp; k=round(b*(l+r)/2)
    return k-F(1,N)<b*l and b*r<k+F(1,N)
def fd(x): x%=1; return min(x,1-x)
def solve(V,N):
    for t in sorted({F(N*k+1,N*v) for v in V for k in range(v) if N*k+1<N*v}):
        if all(fd(v*t)>=F(1,N) for v in V): return t
    return None
