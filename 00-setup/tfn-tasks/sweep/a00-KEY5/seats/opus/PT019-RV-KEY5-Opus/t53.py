"""第 2、3、5、6 项：小盒内 (5.3) 双向逐段对照；与作者 pack.cuts 的候选集逐一比较；统计平手、相触、单点、取等、u=v。
第 7、8 项：Book（所有删法的所有旧段都被封，且每个 X_b 非空）与「所有子集 H 都不超额」的表。"""
import sys, os, itertools, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k5 import *
from math import gcd
spec=importlib.util.spec_from_file_location('a00pack',sys.argv[1]); A=importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
N=int(sys.argv[2]); Wmax=int(sys.argv[3])
from collections import Counter
c=Counter(); book=[]; never=[]; firstbook=None
for V in itertools.combinations(range(1,Wmax+1),N-1):
    if gcd(*V)!=1: continue
    c['表']+=1; rec=analyse(list(V),N)
    allsealed=True; Xne=True; D={}; P={}
    for b,C,X,Y,Pb,rows in rec:
        if set(Pb)!=set(A.cuts(list(V),b)): c['候选集与 pack.cuts 不同']+=1
        D[b]=len(X); P[b]=Pb
        if not X: Xne=False
        for x,J,s,inP in rows:
            c['旧段']+=1
            if s and not inP: c['假阴性']+=1
            if inP and not s: c['假阳性']+=1
            if s: c['被封旧段']+=1
            if x[0]==x[1]: c['单点子题段']+=1
            th=F(1,N); h=floor(b*J[0]+F(1,2))
            if b*J[0]==h-th or b*J[1]==h+th: c['bL 或 bR 取等']+=1
            # 平手：多行同时达左端
            if sum(1 for w in C if (floor(w*x[0])+th)/w==J[0])>1: c['左端平手']+=1
            if not s: allsealed=False
        # u=v 候选是否出现、是否等于某实际被封段
        for l,r in Pb:
            for u in C:
                p=floor(u*l)
                if l==(p+th)/u and r==(p+1-th)/u: c['u=v 候选']+=1; break
    # 相触：不同删法的被封段
    if allsealed and Xne:
        c['Book']+=1; t=None
        from comp import fd as _fd
        book.append(V)
    subs_ok=True
    for k in range(1,N):
        for H in itertools.combinations(V,k):
            if sum(D[b] for b in H)>kappa(set().union(*[P[b] for b in H])): subs_ok=False; break
        if not subs_ok: break
    if subs_ok and Xne: c['所有子集都不超额']+=1; never.append(V)
print(f'N={N} 速度≤{Wmax}：'+'；'.join(f'{k} {v}' for k,v in c.items()))
from k5 import *
def sol(V):
    th=F(1,N)
    for t in sorted({F(N*k+1,N*v) for v in V for k in range(v) if N*k+1<N*v}):
        if all(fd(v*t)>=th for v in V): return t
for V in book[:5]: print('  Book 表',V,'全表首解',sol(V))
for V in never[:5]: print('  所有子集都不超额',V,'Book' if V in book else '非 Book','全表首解',sol(V))
