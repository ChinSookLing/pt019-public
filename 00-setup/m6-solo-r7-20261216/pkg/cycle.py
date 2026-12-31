"""Two grids. N controls the size. Unit slots modulo odd q; optional extra prime shifts."""
from math import gcd,isqrt,lcm
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def fold(r,q):
    return min(r%q,-r%q)
def ok(V,t):
    return 0<t<1 and all((len(V)+1)*fold(v*t.numerator,t.denominator)>=t.denominator for v in V)
def steps(N,q,p):
    assert N<q<2*N and q%2 and prime(p) and 2*p<=N and q%p
    return [r for r in range(1,(p*q-1)//N+1) if r%p and gcd(r,q)==1]
def least(N,q,p,limit):
    # possible folded ratios of consecutive vertices in a walk
    C=steps(N,q,p)
    base=pow(p,-1,q)
    edges={fold(a*base,q) for a in C}
    seen={1};front={1}
    for h in range(1,limit+1):
        nxt={fold(a*x,q) for a in edges for x in front}
        if 1 in nxt:return h
        front=nxt-seen
        seen.update(nxt)
        if not front:break
    return limit+1
def half_length(q):
    # odd q>3, q coprime to 3; for q=2N-1
    assert q>3 and gcd(q,6)==1
    for k in range(1,q):
        for b in range(k+1):
            if fold(pow(2,k,q)*pow(3,-b,q),q)==1:return k,b
    raise AssertionError
def choose(V,p=2,q=None):
    V=tuple(map(abs,V));N=len(V)+1
    if q is None:q=2*N-1
    C=steps(N,q,p)
    if any(v%q==0 for v in V):return 'outside',None
    U=[i for i,v in enumerate(V) if gcd(v,q)==1]
    # Nonunits in the p-core are inert. Other nonunits excluded.
    if any(v%p and gcd(v,q)!=1 for v in V):return 'outside',None
    pos=[k for k in range(1,(q+1)//2) if gcd(k,q)==1]
    slot={fold(pow(V[i],-1,q),q) for i in U}
    for k in pos:
        if k not in slot:
            t=F(k,q);assert ok(V,t);return 'base',t
    if len(U)!=len(pos):return 'excess',None
    Y=[i for i,v in enumerate(V) if v%p!=0]
    if not Y:return 'divide',None
    fail={}
    for i in Y:
        j=pow(V[i],-1,q)
        fail[i]=set()
        for h in range(1,p):
            t=(F(j,q)+F(h,p))%1
            bad=[l for l,w in enumerate(V) if N*fold(w*t.numerator,t.denominator)<t.denominator]
            if not bad:
                assert ok(V,t);return 'shift',t
            l=bad[0];assert l in Y and l not in fail[i]
            r=fold(V[l]*(p*j+q*h),p*q)
            assert r in C and (p*V[l]*pow(V[i],-1,q))%q in (r%q,(-r)%q)
            fail[i].add(l)
    assert len(Y)>=p-1
    n=len(Y)-p+2;T=set(Y[:n]);i=Y[0];seen={}
    while i not in seen:
        seen[i]=len(seen);i=min(T&fail[i])
    length=len(seen)-seen[i]
    assert least(N,q,p,n)<=length<=n
    return 'cycle',None
def wall(q,odd):
    # First coordinate from each folded class, parity according to odd.
    return tuple(i if (i in odd)==bool(i%2) else q-i for i in range(1,(q+1)//2))
def sharp(q):
    h,b=half_length(q)
    n=1;O=set()
    for i in range(h):
        O.add(fold(n,q))
        n=n*(3 if i<b else 1)*pow(2,-1,q)%q
    assert fold(n,q)==1 and len(O)==h
    V=wall(q,O)
    assert choose(V)[0]=='cycle'
    assert all(not ok(V,F(a,2*q)) for a in range(1,2*q))
    return h,b,tuple(sorted(O)),V
def case23():
    q=23;N=12
    U=list(wall(q,{1,2,3,4}))
    M=lcm(*range(1,N+1))
    # put all small denominators into a single even speed
    U[4]=M*((5*pow(M,-1,q))%q)
    V=tuple(U)
    status,t=choose(V)
    assert status=='shift' and all(not ok(V,F(1,k)) for k in range(2,N+1))
    assert all(not ok(V,F(j,q)) for j in range(1,q))
    return V,t
if __name__=='__main__':
    V,t=case23()
    print('N=12',V,t,'folds',[fold(v*t.numerator,t.denominator) for v in V])
    for q in [11,13,17,19,23,29,31,37,97,101,997]:
        h,b,O,V=sharp(q)
        assert least(len(V)+1,q,2,h)==h
        print('q,ell,b,odd classes',q,h,b,O)
        if q in (13,23):
            print('all 2q grid fails',V,'separate witness',next((F(k,d) for d in range(2,100) for k in range(1,d) if ok(V,F(k,d))),None))
    cnt=Counter()
    for q in [11,13,17,19,23,29,31]:
        n=(q-1)//2
        h=half_length(q)[0]
        for r in range(1,h+1):
            for O in combinations(range(1,n+1),r):
                V=wall(q,O)
                typ,t=choose(V)
                direct=any(ok(V,F(k,2*q)) for k in range(1,q+1))
                assert bool(t)==direct
                if r<h:assert t
                cnt[('less' if r<h else 'equal',typ)]+=1
    print('parity subsets',sorted(cnt.items()),sum(cnt.values()))
