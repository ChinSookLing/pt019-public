"""Checks exact integer Fourier coefficients, including actual local failures."""
from transfer import *
from audit9 import child,endpoints
from itertools import combinations
from functools import lru_cache
@lru_cache(None)
def table(m):
    # direct autocorrelation of the triangular coefficient vector
    T={i:m-abs(i) for i in range(1-m,m)}
    C={}
    for i,x in T.items():
        for j,y in T.items():C[i+j]=C.get(i+j,0)+x*y
    return C
def ratio(B,w,d):
    C=[table(scale(x,len(B))) for x in d]
    wts={0:1}
    for u,D in zip(B[:-1],C[:-1]):
        new={}
        for a,p in wts.items():
            for b,q in D.items():
                s=a+u*b
                new[s]=new.get(s,0)+p*q
        wts=new
    def coeff(v):return sum(x*wts.get(v-b*B[-1],0) for b,x in C[-1].items())
    return F(coeff(w),coeff(0))
if __name__=="__main__":
    total=0;record=None
    for V in combinations(range(1,13),4):
        for w in V:
            B=tuple(v for v in V if v!=w)
            s=child(B)
            _,_,_,d,z=demand(B,w,s)
            if z<=0:continue
            if endpoints(B+(w,),[(-r,r) for r in d]+[(z,1-z)]) is not None:continue
            rho=ratio(B,w,d)
            total+=1
            assert 64*rho>1
            row=(rho,B,w,s)
            if record is None or row<record:record=row
    print("empty local single-guard cases checked rho>1/64",total)
    print("least observed rho,B,w,s",record)
    for n in (10,15,20):
        D=4*n*(n-1)
        # two consecutive speeds with low-cost representation produce all the required multiples
        for j in range(1,n//5+1):
            assert j<=2*scale(F(11,D),n-2)-2
        print("locked family N, number of explicit j",n,n//5)
