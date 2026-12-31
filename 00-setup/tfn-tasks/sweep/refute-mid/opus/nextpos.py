"""对全部 (Mid) 失败表：在每个安全分量的 x 区间内取分母最小的 x（Stern–Brocot），统计其分母；
同时取 t 区间内分母最小的 t，与 2N、N 比较。用来看「中点之外下一类该查的位置」。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from detail import comps, farey, F
from collections import Counter
def simplest(a,b):
    # [a,b] 内分母最小（再分子最小）的有理数
    from math import floor, ceil
    q=1
    while True:
        p=ceil(a*q)
        if F(p,q)<=b: return F(p,q)
        q+=1
Cx=Counter(); Ct=Counter(); n=0; ex=[]
for f in sys.argv[1:]:
    N=int(f.split('_')[1])
    for line in open(f):
        if not line.startswith('MIDFAIL'): continue
        V=tuple(map(int,line.split()[1:])); fs=farey(N); n+=1
        best=None
        for a,b in comps(V,N):
            m=(a+b)/2; j,d,fn,e=[x for x in fs if F(x[0],x[1])<=m<F(x[2],x[3])][0]
            xa,xb=d*e*(a-F(j,d)),d*e*(b-F(j,d))
            xs=simplest(xa,xb); ts=simplest(a,b)
            if best is None or xs.denominator<best[0].denominator: best=(xs,ts,(j,d,fn,e))
        Cx[(N,best[0].denominator)]+=1; Ct[(N,'t 分母≤2N' if best[1].denominator<=2*N else 't 分母>2N')]+=1
        if len(ex)<10: ex.append((V,N,str(best[0]),str(best[1]),best[2]))
print('失败表',n,'张')
print('各表最简 x 的分母分布 (N,分母):张数',sorted(Cx.items()))
print('最简 t 的分母：',sorted(Ct.items()))
for e in ex: print('  ',e)
