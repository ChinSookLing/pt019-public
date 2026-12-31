# Hesper A03 own attempt (IDEA/TEST): mod-p equally spaced positions t_j=(x+j)/p, x=c/q menu; exact ints.
import numpy as np, math, itertools
from fractions import Fraction as F
z=np.load('step1.npz'); T=z['T']; n=len(T); N=6; v=np.arange(41)
out=open('hesper-mod7.txt','w')
def P(*a):
    s=' '.join(map(str,a)); print(s); out.write(s+'\n')
# 1) exact block counts: row v (p not | v) at positions k/p+s, open forbidden band (-1/6,1/6)
def blocks(p,g):  # g=gcd(v,p); distinct values spacing g/p, multiplicity g; returns set of possible blocked counts over offset s
    res=set()
    for num in range(0,6*p*12):  # s = num/(72p) fine grid incl. boundaries (exact)
        s=F(num,72*p*g)
        c=0
        for k in range(p):
            y=(F(k*g,p)+s)%1; d=min(y,1-y)
            if d<F(1,6): c+=1
        res.add(c)
    return sorted(res)
for p in (5,6,7,8,9,11,13):
    P('p=%d blocked counts by gcd(v,p):'%p,{g:blocks(p,g) for g in range(1,p+1) if p%g==0 and g<p})
P('(N=6: each row non-multiple of p blocks about 2p/6 positions; five rows ~5p/3 > p, so pure counting needs >= 2p/3 overlap for ANY p)')
def cover(dens):
    ok=np.zeros(n,bool)
    for d in dens:
        for a in range(1,d//2+1):
            r=(a*v)%d; m=np.minimum(r,d-r); g=(N*m>=d)
            idx=np.nonzero(~ok)[0]; ok[idx[g[T[idx]].all(1)]]=True
    return ok
for p in (6,7):
    for Q in (1,2,3,4,6,12):
        dens=sorted({p*q for q in range(1,Q+1)})
        ok=cover(dens); bad=np.nonzero(~ok)[0]
        P('p=%d, x=c/q with q<=%d (t in grids %s): closes %d/%d, fails %d; first failure %s'%(p,Q,dens,ok.sum(),n,len(bad),tuple(T[bad[0]].tolist()) if len(bad) else None))
# class description for p=7,q=1: tables closed by t=a/7 <=> exists a in{1,2,3}: every a*v mod 7 in {2,3,4,5}... i.e. v mod 7 avoids {0, +-a^{-1}}
P('p=7,q=1 closed iff exists a in {1,2,3}: no v_i == 0 or +-a^{-1} (mod 7), i.e. residues avoid {0,+-1},{0,+-4},{0,+-5}= {0,1,6},{0,3,4},{0,2,5}')
ok7=cover([7]); bad=np.nonzero(~ok7)[0]
# among failures of x=0, count those with a multiple of 7
m7=(T[bad]%7==0).any(1).sum(); P('t=a/7 failures:',len(bad),' with a multiple of 7:',int(m7),' without:',len(bad)-int(m7))
