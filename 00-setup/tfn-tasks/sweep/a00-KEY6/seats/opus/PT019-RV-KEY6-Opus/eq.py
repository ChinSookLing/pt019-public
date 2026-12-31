"""第 2、5 项：(6.3) 显式公式、s=3H 边界上 I 内是否有解、Probe (6.1) 双向。精确分数。"""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import combinations_with_replacement as cwr, combinations
import random
def fd(x): x%=1; return min(x,1-x)
def D3(V,N,t): return 0<t<1 and all(fd(v*t)>=F(1,N) for v in V)
def ends(V,N,lo=F(0),hi=F(1,2)):
    return sorted({F(N*k+1,N*w) for w in V for k in range(w) if lo<=F(N*k+1,N*w)<=hi})
# (6.3)
tot=eqb=bad=0
for N in range(5,10):
    H=N-3
    for C in cwr(range(1,H+1),H):
        for s in range(1,3*H):
            ps=[p for p in (H+1,H+2,H+3) if s%p]
            p,q=ps[0],ps[1]
            for b in range(s,4000):
                if b%p or b%q: continue
                j=p-1 if s%p==1 else 1
                t=F(j,p)-F(1,N*b); V=C+(s,b); tot+=1
                if not D3(V,N,t): bad+=1
                if fd(b*t)==F(1,N): eqb+=1
print(f'(6.3) N=5..9、全部核心多重集、s<3H、b<4000 且 p,q 都整除 b：{tot} 张，公式时间失败 {bad}，b 行恰取等 {eqb}')
# s=3H 边界：I 内是否有解
tot=bad=0
for N in range(5,10):
    H=N-3; I=(F(1,N),F(N-1,N*H))
    for s in (3*H-1,3*H,3*H+1):
        for b in range(s,1500):
            V=tuple(range(1,H+1))+(s,b); tot+=1
            inI=[t for t in ends(V,N,I[0],I[1]) if D3(V,N,t)]
            if s>=3*H and not inI: bad+=1
print(f's∈{{3H−1,3H,3H+1}}、核心 1..H、b<1500（N=5..9）：{tot} 张；s≥3H 时 I 内无解的 {bad}')
# Probe (6.1)
random.seed(6); tot=mism=0
for _ in range(400):
    N=random.randint(4,8); C=tuple(random.randint(1,12) for _ in range(random.randint(1,N-2))); Lc=lcm(*C); D=N*Lc
    hit=any(D3(C+(D,),N,t) for t in ends(C+(D,),N))
    Mm=any(all(fd(w*F(j,D))>=F(1,N) and fd(w*F(j+1,D))>=F(1,N) and (w*j)//D==(w*(j+1)-1)//D for w in C) for j in range(1,D-1))
    tot+=1; mism+=hit!=Mm
print(f'Probe (6.1)：随机 {tot} 组，Hit(C,NL) 与 M(C,L) 不一致 {mism}')
