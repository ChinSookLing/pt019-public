from math import isqrt
from functools import lru_cache
def primelist(M):
    ps=[];t=2;P=1
    while True:
        if all(t%p for p in ps if p*p<=t):
            if P*t>M:break
            P*=t;ps.append(t)
        t+=1
    return ps
@lru_cache(None)
def maxtau(M):
    ps=primelist(M)
    def f(i,q,cap):
        if i>=len(ps) or q<ps[i]:return (1,1)
        p=ps[i]
        r=(1,1);t=p
        for e in range(1,cap+1):
            if t>q:break
            d,u=f(i+1,q//t,e)
            r=max(r,(d*(e+1),u*t))
            t*=p
        return r
    return f(0,M,M.bit_length())
def par(N,r):
    R=len(primelist(4*N))-1
    D,z=maxtau(16*N**3+2*N) if r else (0,0)
    A=2**R+3*r*D
    root=isqrt(9*A*A*(2*R+1)-1)+1
    need=max(32*(1+(2*N).bit_length()),16*A,root)
    k=need+need%2
    return R,D,z,k
