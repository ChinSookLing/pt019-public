"""A03 KEY-17 check 5: terminal17.read as a black box; every output D3-checked by A03's own test
(equality legal); any None is re-verified by A03's own exhaustive search over all a/d, d<=N*max
(endpoint completeness bound: some passing time exists iff one of form (Nk+1)/(Nw)... we do NOT rely on it:
we scan every reduced a/d with d up to 2*N*max+2 independently)."""
import sys, itertools, random, time, collections
from math import gcd
from functools import reduce
sys.path.insert(0,'/workspace/work/sweep/key17/a00/PT019-KEY-17-A00')
import terminal17 as T
def ok(W,a,d):
    n=len(W)+1; return 0<a<d and all(n*min((a*v)%d,d-(a*v)%d)>=d for v in W)
def brute(W):
    n=len(W)+1; M=max(map(abs,W))
    for d in range(2,2*n*M+3):
        for a in range(1,d):
            if ok(W,a,d): return (a,d)
    return None
mode=sys.argv[1]
stat=collections.Counter(); bad=[]; n=0; t0=time.time(); maxd=0
def one(W):
    global n,maxd
    n+=1
    r=T.read(tuple(W))
    if r is None:
        b=brute(W); bad.append((W,'None',b))
    else:
        if not ok(W,r[1],r[2]): bad.append((W,'D3FAIL',r))
        stat[r[0]]+=1; maxd=max(maxd,r[2])
if mode=='n8':
    H=int(sys.argv[2]); N=8
    for W in itertools.combinations_with_replacement(range(1,H+1),N-1):
        if reduce(gcd,W)==1: one(W)
elif mode=='nN':
    N=int(sys.argv[2]); H=int(sys.argv[3])
    for W in itertools.combinations_with_replacement(range(1,H+1),N-1):
        if reduce(gcd,W)==1: one(W)
elif mode=='n8max':   # non-decreasing primitive 7-tuples with max exactly in [lo,hi]
    lo,hi=int(sys.argv[2]),int(sys.argv[3]); N=8
    for top in range(lo,hi+1):
        for W in itertools.combinations_with_replacement(range(1,top+1),N-2):
            W=W+(top,)
            if reduce(gcd,W)==1: one(W)
elif mode=='rand':
    rng=random.Random(int(sys.argv[2])); K=int(sys.argv[3])
    for i in range(K):
        N=rng.randint(2,10); H=rng.choice((10,30,100,1000))
        W=[rng.choice((-1,1))*rng.randint(1,H) for _ in range(N-1)]
        if i%5==1: W=[w*rng.choice((2,3,6)) for w in W]   # non-primitive allowed (frozen Input has no primitivity)
        if i%5==2: W[rng.randrange(N-1)]=W[0]             # repeats
        one(W)
print(mode,sys.argv[2:],'tables',n,'routes',sorted(stat.items()),'max denominator',maxd,'failures/None',len(bad),'%.0fs'%(time.time()-t0))
for b in bad[:20]: print('  BAD',b)
