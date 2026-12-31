"""RV-KEY-5 独立实现（A02 Opus）：候选族 P_b（照 §2 文字三条件，允许 u=v）、舊段全封、(5.3) 双向、(5.4) 容量。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comp import comps, fd
from fractions import Fraction as F
from math import floor, ceil
def cands(C,b,N):
    m=N-1; th=F(1,N); be=F(1,m); out=set()
    for u in C:
        for v in C:
            for p in range(u):
                l=(p+th)/u
                for q in range(v):
                    r=(q+1-th)/v
                    if not (0<l<=r<1): continue
                    # 条件1：K ⊆ u 第 p 圈、v 第 q 圈的 θ 闭带
                    if not (r<=(p+1-th)/u and l>=(q+th)/v): continue
                    # 条件2：两条 β 闭带相交
                    if max((p+be)/u,(q+be)/v)>min((p+1-be)/u,(q+1-be)/v): continue
                    # 条件3：同一 h，h−θ<bl≤br<h+θ
                    h=floor(b*l+F(1,2))
                    if h-th<b*l and b*r<h+th: out.add((l,r))
    return out
def sealed(J,b,N):
    l,r=J; h=floor(b*l+F(1,2)); th=F(1,N); return h-th<b*l and b*r<h+th
def analyse(V,N):
    """逐删法：X_b、旧段、实际是否全封、(5.3) 两侧对照。返回每个 b 的记录。"""
    m=N-1; rec=[]
    for i,b in enumerate(V):
        C=[w for j,w in enumerate(V) if j!=i]
        X=comps(C,m); Y=comps(C,N); P=cands(C,b,N)
        rows=[]
        for x in X:
            J=[y for y in Y if not(y[1]<x[0] or x[1]<y[0])][0]
            s=sealed(J,b,N); rep=x[0]
            inP=any(a<=rep<=c for a,c in P)
            rows.append((x,J,s,inP))
        rec.append((b,C,X,Y,P,rows))
    return rec
def kappa(segs):
    end=None; k=0; pts=[]
    for l,r in sorted(segs,key=lambda z:(z[1],-z[0])):
        if end is None or l>end: k+=1; end=r; pts.append(r)
    return k
