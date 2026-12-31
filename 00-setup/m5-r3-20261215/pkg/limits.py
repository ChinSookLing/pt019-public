"""Reproducible obstructions. The direct oracle is for verification only."""
from itertools import groupby
from forest import *
from replay import prim

def small():
    for last in (18,30):
        V=(4,7,17,last)
        votes=[tuple(v for v in V if not 4<=v*(5*k+1)%20<=16) for k in range(4)]
        singles=[sum(u in S for S in votes) for u in V[1:]]
        doubles=[sum(u in S and v in S for S in votes) for u,v in combinations(V[1:],2)]
        triples=sum(len(S)==3 for S in votes)
        assert singles==[2]*3 and doubles==[1]*3 and triples==(last==30)
        assert votes.count(())==(last==18)
        assert sum(c for c,_,_ in maxforest(edges(5,V,4,0,4)))==2
        assert accept(V,16,20) if last==18 else accept(V,11,35)
        print(V,votes,singles,doubles,triples)
def large():
    N=7;T=6
    V=tuple((1 if i<2 else 2*N+1)*T**(N-1)+T**i for i in range(N-1))
    assert all(solve(V,p) is None for p in (1,2,4))
    assert accept(V,1,2*T**(N-1))
    print(V,'safe',1,2*T**(N-1))
    summary={p:[] for p in (1,2,4)}
    for w,ws in groupby(windows(N,V),key=lambda x:x[0]):
        # Build masks only for the finite, independent audit. Not part of solve.
        bits=[]
        for u in V:
            buf=bytearray((w+7)//8)
            for k in range(w):
                if not w<=((N*k+1)*u)%(N*w)<=(N-1)*w:
                    buf[k//8]|=1<<(k%8)
            bits.append(int.from_bytes(buf,'little'))
        for _,L,R in ws:
            for p in (1,2,4):
                val=0
                for i in range(p):
                    lo=L+(R-L)*i//p;hi=L+(R-L)*(i+1)//p
                    masks=[(b>>lo)&((1<<(hi-lo))-1) for b in bits]
                    val+=sum(x.bit_count() for x in masks)-prim(masks)
                summary[p].append(val-(R-L))
    for p,vals in summary.items():
        assert min(vals)>=0
        print('parts',p,'windows',len(vals),'min(E-weight)',min(vals))
if __name__=='__main__':small();large()
