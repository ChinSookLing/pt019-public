"""O2、O3：两张压力表独立复核；同型更坏表的随机构造与 −2M 障碍族。自写 D3 与端点族；A00 的 menu/end_peak 只作诊断。"""
import sys, importlib.util, random
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00r', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def ok(n,V,a,d): return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
def endpoints(n,V):
    return sorted({F(n*k+1,n*w) for w in V for k in range(w) if 2*(n*k+1)<=n*w})
def first(n,V):
    for t in endpoints(n,V):
        if ok(n,V,t.numerator,t.denominator): return t
def smalld(n,V,dmax): return [F(a,d) for d in range(2,dmax+1) for a in range(1,d) if gcd(a,d)==1 and ok(n,V,a,d)]
def minfold(n,V,t): a,d=t.numerator,t.denominator; return min(min(a*v%d,d-a*v%d) for v in V)
def cond82(n,V):   # (8.2)：v≡−2M (mod p) ⇒ (N−1)v≤M
    p=2*n-1; M=max(V); return all((n-1)*v<=M for v in V if (v+2*M)%p==0)
out=[]
n=6
for V in ((288,298,1224,1435,3568),(288,397,1015,1743,3370)):
    t=first(n,V); sd=smalld(n,V,12)
    out.append(f'压力表 {V}：余数 {[v%11 for v in V]}；menu {R.menu(n,V)}；end_peak {R.end_peak(n,V)}；(8.2) {cond82(n,V)}；分母 2..12 可行 {[str(x) for x in sd]}；'
               f'端点族首解 {t}（最小折叠余数 {minfold(n,V,t)}）；3/13 D3 {ok(n,V,3,13)}；1/10 D3 {ok(n,V,1,10)}')
# 同型更坏表：p=2N−1 为质数，折叠类齐全（每类一行），最大行不在末类 N−1，末两类为最快两行，(8.2) 失败
random.seed(8); stats={}
for n in (6,7,9,10):
    p=2*n-1; worst=None; cnt=allfail=0
    for _ in range(4000 if n==6 else 1500):
        cls=list(range(1,n)); random.shuffle(cls)
        # 方向（有向余数取 +i 或 −i），速度递增排列，最后两行对应 cls[-2],cls[-1]
        sp=sorted(random.sample(range(n+1,5000),n-1))
        V=[]
        for c,base in zip(cls,sp):
            r=c if random.random()<0.5 else p-c
            v=base-(base%p)+r
            V.append(v if v>0 else v+p)
        if len(set(V))<n-1: continue
        M=max(V)
        if (M%p) in (n-1,p-n+1): continue          # 最大行不在末类
        if cond82(n,V): continue                    # 要求 (8.2) 失败（−2M 障碍存在）
        if R.end_peak(n,V) is not None: continue
        if R.menu(n,V) is not None: continue
        cnt+=1
        sd=smalld(n,V,2*n)
        if sd: continue
        allfail+=1; t=first(n,V)
        assert t is not None, ('无解!',n,V)
        if worst is None or t.denominator>worst[1].denominator: worst=(V,t)
    stats[n]=(cnt,allfail,worst)
for n,(c,a,w) in stats.items():
    out.append(f'N={n} 同型（折叠类齐全、最大行非末类、(8.2) 失败、end_peak 与 menu 均失手）{c} 张；其中分母 2..2N 也全失败 {a} 张；全部端点族有解；最大首解分母例 {w[0] if w else "-"} → {w[1] if w else "-"}')
print('\n'.join(out))
