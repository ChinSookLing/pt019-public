"""PT-019 Q289. Independent small checks using only Python 3.10+ stdlib.
No exhaustive velocity search. Run without -O; see replay.sh.
"""
from fractions import Fraction as R
from math import gcd, comb
from itertools import combinations
import random
if not __debug__:
    raise RuntimeError("assertions required")

def dist(x):
    return min(x % 1, -x % 1)

def score(V, t):
    return min(dist(v*t) for v in V)

def contacts(N,V,t):
    return tuple(v for v in V if N*dist(v*t) == 1)

def intersect(A,B):
    i=j=0
    out=[]
    while i<len(A) and j<len(B):
        a,b=A[i]
        c,d=B[j]
        if max(a,c) <= min(b,d):
            out.append((max(a,c),min(b,d)))
        i+=int(b<=d)
        j+=int(d<=b)
    return out

def safe(V,delta):
    S=[(R(0),R(1))]
    for v in V:
        S=intersect(S,[((k+delta)/v,(k+1-delta)/v) for k in range(v)])
        if not S: break
    return S

def exact_peak(V):
    # Every global maximum is either at 1/2 in every phase or has opposite slopes.
    Ds={2*v for v in V}|{u+v for u,v in combinations(V,2)}
    best=R(0)
    for d in Ds:
        for k in range(1,d):
            num=min(min(k*v%d,(-k*v)%d) for v in V)
            if num*best.denominator>d*best.numerator:
                best=R(num,d)
    return best

A8=(1,4,5,6,7,11,13)
A32=(*range(1,30),31,90)
# These are only the 12 named examples, not a scan of Table 3-1's boxes.
names=[tuple(range(1,N)) for N in range(3,11)]
names.extend([(1,3,4,7),(1,3,4,5,9),(1,2,3,4,5,7,12),A8])
for V in names+[A32]:
    N=len(V)+1
    assert gcd(*V)==1
    S=safe(V,R(1,N))
    assert S and all(t==u for t,u in S)
    assert exact_peak(V)==R(1,N)
    assert all(v%N for v in V)
    hits={str(t):contacts(N,V,t) for t,_ in S}
    print("N",N,"V",V,"all maxima and ALL contacts",hits)
    for t,_ in S:
        assert score(V,t)==R(1,N)
        assert any((v*t)%1==R(1,N) for v in V)
        assert any((-v*t)%1==R(1,N) for v in V)
    if V==A8:
        assert [t for t,_ in S]==[R(k,8) for k in (1,3,5,7)]
        assert hits["3/8"]==hits["5/8"]==(5,11,13)
        print("ML-1 refuted, residues at 3/8",tuple(v*3%8 for v in V))
    else:
        assert all(len(h)==2 for h in hits.values())
    if V==A32:
        assert [t for t,_ in S]==[R(k,32) for k in range(1,32,2)]
        assert max(V)>2*N
        print("ML-2 refuted",max(V),">",2*N)
V=(*A8,17)
assert exact_peak(V)==R(1,8) and all(score(V,R(k,q))<=R(1,9)
    for q in range(9,61) for k in range(1,q) if gcd(k,q)==1)
print("N=9 named near example OK")
for N,B,total in [(3,60,1101),(4,100,135739),(5,60,455041),(6,40,641166),
                  (7,25,176148),(8,50,99884400),(9,40,76904685),(10,30,14307150)]:
    exact={}
    for g in range(B,0,-1):
        exact[g]=comb(B//g,N-1)-sum(exact[h] for h in range(2*g,B+1,g))
    assert (exact[1] if N<=7 else comb(B,N-1))==total
print("Table 3-1 column sizes OK by divisibility counts, no completeness claim")
for q,M in [(100,R(83,167)),(1000,R(833,1667))]:
    assert exact_peak((q,2*q+1,3*q))==M
    print("Section 4",q,M)

def H(t):
    return t*t+(t%1)*(1-t%1)

def B2(t):
    z=t%1
    return z*z-z+R(1,6)

def overlap(u,v,N):
    g=gcd(u,v)
    a,b=u//g,v//g
    x,y=R(a+b,N),R(abs(a-b),N)
    ans=R(4,N*N)+(B2(y)-B2(x))/(a*b)
    assert ans==(H(x)-H(y))/(a*b)
    # Inclusion-exclusion via simultaneous good intervals, endpoints have no mass.
    m=sum((r-l for l,r in safe((u,v),R(1,N))),R(0))
    assert ans==m-1+R(4,N)
    return ans

rng=random.Random(1)
pairs=[(u,v,N) for N in range(3,9) for u,v in combinations(range(1,13),2)]
randoms=[(rng.randint(1,400),rng.randint(1,400),rng.randint(3,12)) for _ in range(300)]
pairs.extend((u,v,N) for (u,v,N) in randoms if u!=v)
assert len(pairs)==694
pairs.extend((u,u,N) for N in range(3,9) for u in (1,2,3,7))
for u,v,N in pairs: overlap(u,v,N)
assert (overlap(1,3,4),overlap(1,7,4))==(R(1,6),R(3,14))
print("Pair tests: 694 unequal + 24 equal, three evaluations agree")

def replace(N,b,w):
    return tuple(v for v in range(1,N) if v!=b)+(w,)

def upper_peak(N,b,a):
    c=N-b
    assert c<b and a>=2
    p=next(j for j in range(c,b) if gcd(j,b)==1)
    k=(-pow(p,-1,b))%b
    t=(k+R(1,a*b+p))/b
    V=replace(N,b,a*b)
    target=R(a,a*b+p)
    assert score(V,t)==target
    if p>=a*c:
        assert score(V,R(1,N))==R(1,N)
    return max(R(1,N),target)

def strict(N,b,m):
    # One speed w=mN replaces b. Strict witness, with no search over time.
    w=m*N
    assert m>=1 and 1<=b<N
    if 2*b>N:
        if w%b: return R(1,b)
        a=w//b
        h=(R(1,a*N)+min(R(N-b,N*(N-1)),R(2,a*N)))/2
        return (1+h)/b
    lo=R(1,2*N)
    hi=R(N-b,N*(N-1))
    for sign in (1,-1):
        t=(1+sign*lo)/b
        if dist(w*t)>0:
            if N==2*b and dist(w*t)==R(1,N):
                return t+ (1 if (w*t)%1==R(1,N) else -1)*min(lo,hi-lo,R(1,N*w))/(2*b)
            h=lo+min((hi-lo)/2,(dist(w*t)-R(1,N))*b/(2*w))
            return ((1+sign*h)/b)%1
    assert m%(2*b)==0
    return ((1+lo+R(b,N*w)+min((hi-lo-R(b,N*w))/2,R(b,2*N*w)))/b)%1


# Targeted input parameters only. No exhaustive scans.
cases=[(32,30,3),(8,6,2),(8,6,3),(7,5,2),(7,4,2),(8,7,3),
       (11,8,2),(5,3,5),(10,7,3),(4,3,4),(3,2,2),(12,10,6),
       (11,9,2),(9,5,2),(16,14,7),(26,24,2),(15,12,4)]
for N,b,a in cases:
    W=replace(N,b,a*b)
    assert exact_peak(W)==upper_peak(N,b,a)
print("High missing row peak tests",len(cases))
cases=[(3,1,1),(3,2,2),(4,2,3),(4,2,4),(5,1,2),(6,2,1),(6,3,5),
       (7,3,2),(8,4,1),(9,4,8),(10,3,3),(12,5,2),(32,30,15),
       (32,30,15*10**48),(32,16,32),(43,21,10**33+2),(499,1,10**77)]
for N,b,m in cases:
    t=strict(N,b,m)
    assert 0<t<1 and score(replace(N,b,m*N),t)>R(1,N),(N,b,m,t)
print("One replacement with multiple of N: strict witnesses",len(cases))
print("ALL OK")
