"""Rebuild R2 sample, compare forest results with an independent finite oracle."""
from collections import Counter
from math import gcd
from random import Random
from forest import solve,gate2,windows
import csv

def prim(masks):
    # Tiny audit only. Bit j of a mask denotes a veto at position j.
    used=0;weight=0;best=[0]*len(masks)
    for _ in range(len(masks)):
        i=max(range(len(best)),key=best.__getitem__)
        weight+=best[i];best[i]=-1
        for j in range(len(best)):
            if best[j]>=0:best[j]=max(best[j],(masks[j]&masks[i]).bit_count())
    return weight

def oracle(V):
    N=len(V)+1;g=gcd(*V);U=sorted({v//g for v in V})
    rows={}
    intervals=list(windows(N,U))
    for w in U:
        rows[w]=[sum(1<<k for k in range(w) if not w<=((N*k+1)*v)%(N*w)<=(N-1)*w) for v in U]
    for parts in (1,2,4):
        for w,L,R in intervals:
            val=0
            for i in range(parts):
                l=L+(R-L)*i//parts;r=L+(R-L)*(i+1)//parts
                masks=[(b>>l)&((1<<(r-l))-1) for b in rows[w]]
                val+=sum(x.bit_count() for x in masks)-prim(masks)
            if val<R-L:return parts
    return 0

def run(seed,ns,mn,mx,size,name):
    r=Random(seed);counts=Counter()
    with open(name+'.tsv','w',newline='') as fp:
        out=csv.writer(fp,delimiter='\t',lineterminator='\n')
        out.writerow(('N','V','R2','pieces','a','D','anchor','k','L','R','excess','tree_weight'))
        for N in ns:
            c=Counter()
            for i in range(size):
                V=tuple(sorted(r.sample(range(mn,mx+1),N-1)))
                prev=gate2(V);route=prev[-1] if prev else 'MISS'
                if route not in ('choice','MISS'):
                    c['R2']+=1;continue
                for p in (1,2,4):
                    a=solve(V,p)
                    if a:break
                if not a:p=0
                if name=='same':assert oracle(V)==p,(V,p)
                c[str(p)]+=1
                if a:
                    x,y=a[:2]
                    assert 0<x<y and all(y<=N*(x*v%y)<=(N-1)*y for v in V)
                out.writerow((N,','.join(map(str,V)),route,p,*(a[:8] if a else ['']*8)))
            print(name,N,sum(c.values()),sorted(c.items()))
            counts.update(c)
    print(name,'total',sorted(counts.items()))
if __name__=='__main__':
    run(259,(5,7,8,12,16,24),35,300,100,'same')
    run(261,(7,8,12,16),300,2500,25,'new')
