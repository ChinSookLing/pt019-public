from fractions import Fraction as F
from itertools import product
def safe(n,V,t):
    a=t.numerator; d=t.denominator
    return 0<a<d and all(n*min(v*a%d,(-v*a)%d)>=d for v in V)
def pieces(s,V):
    A=[(F(0),F(1))]
    for w in V:
        D=[]
        for l,r in A:
            for k in range(int(l*w),min(w,int(r*w)+1)):
                a=max(l,F(s*k+1,s*w)); z=min(r,F(s*k+s-1,s*w))
                if a<=z:D.append((a,z))
        A=D
    return A
def cuts(V,b):
    # potential closed cells [L,R] with left support u, right support v
    m=len(V);n=m+1; C=[w for w in V if w!=b]
    lo={};hi={}; res=set()
    for u in C:
        for p in range(u):
            L=F(n*p+1,n*u);j=int(b*L+F(1,2))
            if n*abs(b*L-j)<1:lo.setdefault(j,[]).append((L,F(m*p+1,m*u),u,p))
            R=F(n*p+n-1,n*u);j=int(b*R+F(1,2))
            if n*abs(b*R-j)<1:hi.setdefault(j,[]).append((R,F(m*p+m-1,m*u),u,p))
    for j in lo.keys()&hi.keys():
        for (l,x,u,p),(r,y,v,q) in product(lo[j],hi[j]):
            if max(x,F(m*q+1,m*v))>min(y,F(m*p+m-1,m*u)):continue
            if not (F(n*q+1,n*v)<=l and r<=F(n*p+n-1,n*u)):continue
            res.add((l,r))
    return res
def capacity(L):
    end=-1; out=[]
    for l,r in sorted(L,key=lambda z:(z[1],-z[0])):
        if l>end:
            out.append(r);end=r
    return out
