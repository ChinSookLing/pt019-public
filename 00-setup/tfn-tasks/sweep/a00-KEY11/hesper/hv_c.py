# A03 §4 sharp bounds, own brute force via packed bitmasks (one big int per speed; segment per denominator, d ascending from bit 0).
import sys, random
from math import gcd
from functools import reduce
from itertools import combinations
from collections import Counter
N=int(sys.argv[1]); DMAX=int(sys.argv[2]); VMAX=30
segs=[]; off=0
for d in range(2,DMAX+1): segs.append((d,off)); off+=d-1
def mask(v):
    M=0
    for d,o in segs:
        for a in range(1,d):
            r=(a*v)%d
            if N*min(r,d-r)>=d: M|=1<<(o+a-1)
    return M
MK={v:mask(v) for v in range(1,VMAX+1)}
starts=[o for d,o in segs]
import bisect
def mind(M):
    low=(M&-M).bit_length()-1
    i=bisect.bisect_right(starts,low)-1
    d,o=segs[i]; return d, low-o+1
k=N-1
worst=0; worstset=None; dist=Counter(); bad=0; cnt=0
pworst=0; pworstset=None; pdist=Counter()
# DFS over increasing k-sets with prefix ANDs
def rec(start,depth,M,chosen):
    global worst,worstset,bad,cnt,pworst,pworstset
    if depth==k:
        cnt+=1
        if M==0: bad+=1; return
        d,a=mind(M)
        dist[d]+=1
        if d>worst: worst=d; worstset=(tuple(chosen),a)
        if reduce(gcd,chosen)==1:
            pdist[d]+=1
            if d>pworst: pworst=d; pworstset=(tuple(chosen),a)
        return
    for v in range(start,VMAX+1-(k-depth-1)):
        chosen.append(v); rec(v+1,depth+1,M&MK[v],chosen); chosen.pop()
rec(1,0,(1<<off)-1,[])
print('N',N,'DMAX',DMAX,'increasing distinct %d-sets'%k,cnt,'with no d<=DMAX:',bad)
print('max least denominator (all):',worst,worstset)
print('max least denominator (primitive):',pworst,pworstset,' primitive count',sum(pdist.values()))
print('primitive least-denominator distribution:',' '.join('%d=%d'%(d,pdist[d]) for d in sorted(pdist)))
print('NOTE: any multiset of <=%d speeds in 1..30 (repeats, non-primitive, fewer rows) has its distinct set contained in some increasing %d-set; masks are monotone under subsets, so the above covers all of them.'%(k,k))
