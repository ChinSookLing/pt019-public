"""第 6(b) 项：假初始段表（超过 N 的大行多于 k 条，定理 A 之外）。
核心 = 1..N−1 去掉若干缺值 M（含 (N/2,N] 的全部质数）；补回同样多条大行（总行数 = N−1），
每条大行以 CRT 定余：对每个缺值 p 取余 0（封 1/p）或 1..H 中的值（填满小余数，仿击穿 Gate），再加随机大倍数。"""
import random, sys
from math import gcd, prod
random.seed(int(sys.argv[1])); out=[]
def crt(res):
    x,m=0,1
    for r,p in res:                      # 只用两两互素的质数模
        t=((r-x)*pow(m,-1,p))%p; x+=m*t; m*=p
    return x,m
for _ in range(int(sys.argv[2])):
    N=random.randint(8,40); H=N-3
    primes=[p for p in range(N//2+1,N+1) if all(p%q for q in range(2,p))]
    extra=random.sample([v for v in range(2,N) if v not in primes],random.randint(0,3))
    M=sorted(set(primes+extra))
    if not M: continue
    core=[v for v in range(1,N) if v not in M]
    big=[]
    for i in range(N-1-len(core)):
        res=[]
        for p in primes:
            res.append((0 if random.random()<0.4 else random.randint(1,min(H,p-1)),p))
        x,m=crt(res)
        v=x+m*random.randint(1,1000)
        for e in extra:
            if random.random()<0.5: v*=e        # 合数缺值：直接乘入以封 1/e
        big.append(v)
    V=core+big
    if len(V)>N-1: V=V[:N-1]
    out.append(f'{N} {len(V)} '+' '.join(map(str,V)))
print('\n'.join(out))
