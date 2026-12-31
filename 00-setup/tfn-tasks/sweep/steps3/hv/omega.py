from g import *
from R import *
def comps_iv(Z,beta):
    out={}
    for zi in set(Z):
        for k in range(zi):
            u=(k+beta)/zi
            if u>=1: continue
            if all(beta<=(z*u)%1<=1-beta for z in Z):
                n=tuple(floor(z*u) for z in Z)
                ur=min(Fr(n[i]+1,1)-beta for i in range(len(Z)) for _ in [0]) if False else min((n[i]+1-beta)/Z[i] for i in range(len(Z)))
                if n not in out or u<out[n][0]: out[n]=(u,ur)
    return out
def peak(Z,ul,ur):
    C={ul,ur}
    m=len(Z)
    for i in range(m):
        for s in range(2*Z[i]+1):
            C.add(Fr(2*s+1,2*Z[i]))
        for j in range(m):
            for a in range(-Z[i]-Z[j]-1,Z[i]+Z[j]+2):
                if Z[i]+Z[j]: C.add(Fr(a,Z[i]+Z[j]))
                if Z[i]!=Z[j]: C.add(Fr(a,Z[i]-Z[j]))
    best=None
    for u in C:
        if ul<=u<=ur:
            f=min(fold(z*u) for z in Z)
            if best is None or f>best[0]: best=(f,u)
    return best[1]
def omega(V):
    N=len(V)+1; th=Fr(1,N); be=Fr(1,N-1)
    for A in dirs(V):
        for c,dp,Z in merges(V,A):
            for n,(ul,ur) in comps_iv(Z,be).items():
                L,R=LR(V,A,n,th)
                if L is None or R is None: continue
                us=peak(Z,ul,ur); gu=dp*us
                Pp=gu-L; Pm=R-gu
                b=ceil(gu) if Pm>=Pp else floor(gu)
                if L<=b<=R: return True
    return False
if __name__=='__main__':
    import sys
    tight=[]
    for N in range(4,10):
        H={4:12,5:12,6:12,7:14,8:13,9:13}[N]
        for V in combinations(range(1,H+1),N-1):
            g=0
            for v in V: g=gcd(g,v)
            if g!=1 or all(v%2 for v in V): continue
            if not all(any(v%q==0 for v in V) for q in range(2,N)): continue
            m=M(V)
            if Fr(1,N)<=m<Fr(1,N-1): tight.append(V)
    for V in [(2,5,7,12,17,19)]: tight.append(V)
    fails=[V for V in tight if not omega(V)]
    print('tight',len(tight),'omega fails',len(fails),fails[:10])
    print('(1,2,3)',omega((1,2,3)),'(1,3,4,5,9)',omega((1,3,4,5,9)))
