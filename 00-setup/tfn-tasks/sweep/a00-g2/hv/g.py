from fractions import Fraction as Fr
from math import gcd, floor, ceil
from itertools import combinations
import sys
def fold(x): x=x%1; return min(x,1-x)
def M(V):
    best=Fr(0); C=set()
    for i in range(len(V)):
        for j in range(len(V)):
            s=V[i]+V[j]
            for k in range(1,s): C.add(Fr(k,s))
            if V[i]>V[j]:
                dd=V[i]-V[j]
                for k in range(1,dd): C.add(Fr(k,dd))
    for t in C:
        if 0<t<1:
            m=min(fold(v*t) for v in V)
            if m>best: best=m
    return best
def rr(V,A):
    r=Fr(0)
    for i in range(len(V)):
        for j in range(i+1,len(V)):
            r=max(r,Fr(abs(V[j]*A[i]-V[i]*A[j]),V[i]+V[j]))
    return r
def dirs(V):
    bps=sorted({Fr(2*s+1,2*v) for v in V for s in range(v) if Fr(2*s+1,2*v)<=Fr(1,2)}|{Fr(0),Fr(1,2)})
    out=set()
    for a,b in zip(bps,bps[1:]):
        x=(a+b)/2; A=tuple(round(v*x) for v in V)
        r=rr(V,A)
        if 0<r<Fr(1,2): out.add(A)
    return out
def merges(V,A):
    Zs=set()
    d=len(V)
    for i in range(d):
        for j in range(i+1,d):
            p=A[i]-A[j]; q=V[i]-V[j]
            # c*q + d'*p =0 -> (c,d')=(p,-q)/g
            g=gcd(p,q)
            if g==0: continue
            c,dp=p//g,-q//g
            for s in (1,-1):
                Z=tuple(s*c*V[k]+s*dp*A[k] for k in range(d))
                if all(z>0 for z in Z): Zs.add((s*c,s*dp,Z))
    return Zs
def comps(Z,beta):
    ns=set()
    for zi in set(Z):
        for k in range(zi):
            u=(k+beta)/zi
            if u>=1: continue
            if all(beta<=(z*u)%1<=1-beta for z in Z): ns.add(tuple(floor(z*u) for z in Z))
    return ns
def LR(V,A,n,theta):
    L=None;R=None;d=len(V)
    for i in range(d):
        for j in range(d):
            if i==j: continue
            D=V[j]*A[i]-V[i]*A[j]
            F=V[j]*(n[i]+theta)-V[i]*(n[j]+1-theta)
            if D>0: q=Fr(F,1)/D; L=q if L is None or q>L else L
            elif D<0: q=Fr(F,1)/D; R=q if R is None or q<R else R
    return L,R
def G(V):
    N=len(V)+1; theta=Fr(1,N); beta=Fr(1,N-1)
    tried=0
    for A in dirs(V):
        for c,dp,Z in merges(V,A):
            for n in comps(Z,beta):
                tried+=1
                L,R=LR(V,A,n,theta)
                if L is not None and R is not None and ceil(L)<=floor(R): return True,(A,Z,n,L,R),tried
    return False,None,tried
if __name__=='__main__':
    V=(1,2,3,5,6,7,8); print('N8 example G',G(V)[0], 'tried',G(V)[2], 'M',M(V))
    print('N8 dirs',sorted(rr(V,A) for A in dirs(V)))
