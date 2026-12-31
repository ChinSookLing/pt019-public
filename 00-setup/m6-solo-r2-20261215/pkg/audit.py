"""Exhaustive small rational comparison is confined to this file."""
from multi import *
from itertools import product
from collections import Counter

def oracle(u):
    W=max(u);events=[]
    for b in range(1,2*W+1):
        for a in range(0,b//2+1):
            if gcd(a,b)>1:continue
            possible_m=[range((2*a*v+b-1)//(2*b),(2*a*v+b)//(2*b)+1) for v in u]
            for m in product(*possible_m):
                err=max(abs(a*v-b*z) for v,z in zip(u,m))
                events.append((F(err,b),m))
    # Independent integer triangular elimination
    piv={};mins=[]
    for rho,m in [(None,u)]+sorted(events):
        x=list(m)
        for i in range(len(u)):
            if x[i]:
                if i not in piv:
                    piv[i]=x
                    if rho is not None:mins.append(rho)
                    break
                y=piv[i]
                x=[a*y[i]-b*x[i] for a,b in zip(x,y)]
        if len(piv)==len(u):break
    assert len(mins)==len(u)-1
    return mins

def test(u):
    seq=list(successive(u));vals=[v for a,m,v in seq]
    assert vals==oracle(u),(u,vals,oracle(u))
    N=len(u)+1;d=N-2
    assert prod(vals)*sum(u)<=2**d
    hits=[]
    for k in range(1,d+1):
        st=[(x,m) for x,m,r in seq[:k]]
        got=lift(u,st)
        R=F(k,N*(N-k))
        if sum(vals[:k])<=2*R or harmonic(2*len(u))*sum(x*x for x in vals[:k])<=2*R**2:
            assert got
        if got:
            assert 't' in got
            a,b=got['t'].as_integer_ratio()
            assert 0<a<b and all(b<=N*(a*x%b)<=(N-1)*b for x in u)
            hits.append(k)
    if not hits:assert sum(u)<=bounds(N)[3]
    return hits[0] if hits else 0
if __name__=='__main__':
    for n,M in [(2,9),(3,8),(4,6)]:
        c=Counter();smallest=None
        for u in combinations(range(1,M+1),n):
            if gcd(*u)!=1:continue
            j=test(u);c[j]+=1
            if j>1 and not smallest:smallest=u
        print('N',n+1,'count',sum(c.values()),'first k (0 means no hit)',sorted(c.items()),'first multi',smallest,flush=True)
    for u in [(1,4,6),(1,2,3)]:
        steps=[]
        for a,m,r in successive(u):
            steps.append((a,m))
            print(u,'direction',a,m,r,'result',lift(u,steps))
