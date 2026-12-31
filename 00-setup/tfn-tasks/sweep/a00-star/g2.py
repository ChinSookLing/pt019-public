"""Exact enumeration routines adapted from PT-019 G2. Python 3.10+."""
from fractions import Fraction as F
from math import gcd
from itertools import combinations, permutations
from collections import Counter

X=(1,2,3,5,7,8,12)
Y=(2,5,7,12,17,19)

def peak(V):
    # A peak below 1/2 has an increasing and a decreasing active row.
    # At 1/2 every row has a corner. Include those times too.
    den={v+w for v,w in combinations(V,2)} | {2*v for v in V}
    return max((min(min(v*a%q,-v*a%q) for v in V)*F(1,q),-F(a,q))
               for q in den for a in range(1,q//2+1))

def rad(V,A):
    n,d=0,1
    for i in range(len(V)):
        for j in range(i):
            x,y=abs(V[i]*A[j]-V[j]*A[i]),V[i]+V[j]
            if x*d>n*y:n,d=x,y
    return F(n,d)

def div(V,A):
    return gcd(*(v*b-w*a for (v,a),(w,b) in combinations(zip(V,A),2)))

def dirs(V):
    # All nearest-integer words, grouped at simultaneous half-integers.
    events={}
    for j,v in enumerate(V):
        for k in range(v//2):
            events.setdefault(F(2*k+1,2*v),[]).append(j)
    A=[0]*len(V);L=[]
    for t in sorted(events):
        for j in events[t]:A[j]+=1
        r=rad(V,A)
        assert 0<r<F(1,2)
        L.append((r,tuple(A)))
    return sorted(L)

def merges(V,A):
    W=set()
    for i,j in combinations(range(len(V)),2):
        c,d=A[j]-A[i],V[i]-V[j]
        g=gcd(c,d);c//=g;d//=g
        Z=tuple(c*v+d*a for v,a in zip(V,A))
        if max(Z)<0:c,d,Z=-c,-d,tuple(-z for z in Z)
        if min(Z)>0:W.add((c,d,Z))
    assert W
    return sorted(W)

def words(Z,m):
    seen=set()
    for z in sorted(set(Z)):
        q=m*z
        for k in range(z):
            p=m*k+1
            if all(z<=w*p%q<=q-z for w in Z):
                n=tuple(w*p//q for w in Z)
                if n in seen:continue
                seen.add(n)
                yield p,q,n

def entry(V,A,n):
    N=len(V)+1;L=[];R=[]
    for i,j in permutations(range(len(V)),2):
        v,w=V[i],V[j]
        D=w*A[i]-v*A[j]
        H=w*(N*n[i]+1)-v*(N*n[j]+N-1)
        if D:(L if D>0 else R).append((F(H,N*D),v,w))
        else:assert H<=0
    return max(L),min(R)

def values(bits):
    while bits:
        one=bits&-bits
        yield one.bit_length()
        bits-=one

def mask(rows):
    return sum(1<<(v-1) for v in rows)

def candidates(B,m):
    # Any V with M<1/m hits all these sets. At a node branch on the
    # first selected row in a missing set. No choice is used twice.
    rows=range(1,B+1)
    obligations=set()
    for q in range(2,2*B+1):
        for j in range(1,q//2+1):
            if gcd(j,q)==1:
                obligations.add(mask(v for v in rows if m*min(j*v%q,-j*v%q)<q))
    def rec(chosen,allowed,pending):
        rem=m-chosen.bit_count()
        if allowed.bit_count()<rem:return
        if not pending:
            for add in combinations(values(allowed),rem):
                yield tuple(values(chosen|mask(add)))
            return
        if rem==0:return
        pivot=min((s&allowed for s in pending),key=int.bit_count)
        for v in values(pivot):
            a=1<<(v-1);allowed^=a
            yield from rec(chosen|a,allowed,[s for s in pending if not s&a])
    yield from rec(0,(1<<B)-1,sorted(obligations))

