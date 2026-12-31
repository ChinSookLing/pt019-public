"""第 8 项：同一框架放进 N 行（真无解）表 V=(1,…,N)：逐删法 X_b、实封、需/容；检查所有子集 H 是否都不超额。
另：第 6 项 (5.2) 在 N=5 速度≤12 全部实际被封段上（取实际左、右达界行，允许 u=v）逐一核对。"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k5 import *
from math import gcd
def sol(V,N):
    th=F(1,N)
    for t in sorted({F(N*k+1,N*v) for v in V for k in range(v) if N*k+1<N*v}):
        if all(fd(v*t)>=th for v in V): return t
for N in (4,5,6):
    V=tuple(range(1,N+1)); rec=analyse(list(V),N); D={};P={}
    line=[]
    for b,C,X,Y,Pb,rows in rec:
        D[b]=len(X); P[b]=Pb; line.append(f'{b}:{len(X)}/{kappa(Pb)}/实封{sum(s for *_,s,_ in rows)}')
    worst=max(sum(D[b] for b in H)-kappa(set().union(*[P[b] for b in H])) for k in range(1,N+1) for H in itertools.combinations(V,k))
    print(f'N={N} 行数 N 的表 {V}：全表解 {sol(V,N)}；各删法 需/容/实封 '+'，'.join(line)+f'；所有子集 H 中 Σ需−容 的最大值 {worst}（≤0 即永不超额）')
# (5.2)
N=5; bad=tot=0
def Fb(b,w,N): g=gcd(b,w); return g*((b+w-1)//(N*g))
for V in itertools.combinations(range(1,13),N-1):
    if gcd(*V)!=1: continue
    for b,C,X,Y,Pb,rows in analyse(list(V),N):
        for x,J,s,inP in rows:
            if not s: continue
            L,R=J; th=F(1,N)
            us=[w for w in C if (floor(w*x[0])+th)/w==L]; vs=[w for w in C if (floor(w*x[0])+1-th)/w==R]
            for u in us:
                for v in vs:
                    g=gcd(u,v); tot+=1
                    if not b*g*(-(-(u+v)//((N-1)*g)))<=v*Fb(b,u,N)+u*Fb(b,v,N): bad+=1
print(f'(5.2) N=5 速度≤12：实际被封段的 (u,v) 组合 {tot}，违反 {bad}')
