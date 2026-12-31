"""Exact finite controls for DIRECTZ. Python 3.10+, standard library."""
from math import gcd
from fractions import Fraction as F
from collections import deque

def grid():
    checked=hits=0
    for n in range(4,31):
        for p in range(2,n//2+1):
            D,A=n*(p-1)+p,2*p*(p-1)
            for w in range(1,2*n+1):
                R=1+(w+2*p)%3
                C=n*w*R
                g=gcd(w,p)
                slots=set()
                for j in range(1,p):
                    left=p*R if j*w%p==0 else 0
                    for t in range(left,min(C,4*n*R+1)):
                        checked+=1
                        u=(j*C+t)*w
                        d=p*C
                        rem=u%d
                        if n*min(rem,d-rem)>=d: continue
                        k=(u+d//2)//d
                        r=p*k-j*w
                        assert r>0 and r%g==0 and n*R*g<t+p*R
                        rank=r-r//p-((j-1)*g)//p
                        code=2*p*R*rank+t-(n*r+p)*R
                        assert 0<code and D*code<=A*t and code not in slots
                        slots.add(code)
                        hits+=1
    print('ticks',checked,'strict hits',hits,'rank injection and charge PASS')

def primes(n):
    return [p for p in range(2,n//2+1) if all(gcd(p,j)==1 for j in range(1,p))]

def word(N,P):
    assert P[0][1]==0
    last={}
    for i,(x,k) in enumerate(P):
        assert k>last.get(x,-1)
        if i: assert k>0 and x!=P[i-1][0]
        last[x]=k
    U={P[-1][0]:2*P[-1][1]}
    pred={}
    for (i,a),(j,b) in zip(P,P[1:]):
        pred.setdefault(j,[]).append((i,N*b-1,N*a+1))
    q=deque(U)
    while q:
        j=q.popleft()
        for i,A,B in pred.get(j,[]):
            u=(B*U[j]-1)//A
            if u==0: return None
            if i not in U or U[i]>u:
                U[i]=u
                q.append(i)
    return U

def count(n,p,c):
    return ((c-1)*(n*(p-1)+p))//(2*p*c)+1
def limits(n,p,c):
    return ((n-p-c)//(p*c)+1,(n-p)//c+1,count(n,p,c))

def controls():
    ntests=0
    for n in list(range(4,41))+[90]:
        fr=sorted(F(k,v) for v in range(1,n+1) for k in range(v//2+1) if gcd(k,v)==1)
        P=[(x.denominator,x.numerator) for x in fr]
        U=word(n,P)
        assert U=={i:i for i in range(1,n+1)}
        last=dict(P)
        for p in primes(n):
            for c in range(2,n):
                b,u,z=limits(n,p,c)
                assert sum(last[i]>=b and U[i]>=u for i in last)>=z
                ntests+=1
        # all heights large, all positive turns equal; no sufficiently steep edge
        H=n**3
        W=[(1,0)]+[(i,H) for i in range(2,n)]+[(1,H)]
        assert word(n,W) is None
        assert all(n-1>=count(n,p,c) for p in primes(n) for c in range(2,n))
    print('extra-label Farey cases',ntests,'and high plateaux PASS')
    for p,c in [(2,2),(3,2),(5,2),(7,3),(11,4),(3,10)]:
        print('N=90 p,c',p,c,'minimum turn, minimum reachable height, required labels',limits(90,p,c))

def family(n):
    B=n*(n-1)
    V=[*range(1,n-1),B]
    a,d=B+1,n*B
    assert min(min((v*a)%d,d-(v*a)%d)*n for v in V)==d
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    best=None
    # At fixed s the most favourable M is the largest admissible one.
    # Between jump points the gap decreases, and at the jump it still
    # excludes the rows that become active immediately to the right.
    for p in range(2,n//2+1):
        M=min(v for v in V if gcd(p,v)>1)
        cut=[F((n*gcd(p,v)-p)*M,v) for v in V]
        for t in sorted({u for u in cut if p<u<n*M}|{F(n*M)}):
            active=sum(u<t for u in cut)
            gap=active-F(n*(p-1)+p,2*p)*(1-p/t)
            assert gap>0
            rec=gap,p,M,t,active
            if best is None or best>rec: best=rec
    if n==90: print('N=90 family minimum surplus, p, M, s, active',*best,'D3',a,d)
grid()
controls()
for n in list(range(6,41))+[90]:
    family(n)
print('uniform bound control 6..40 and 90 PASS')
