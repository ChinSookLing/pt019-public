"""Selected exact checks for the A00 Neon note. No input census."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm,comb
if not __debug__:
    raise RuntimeError('Run without -O')
def dist(x):
    return min(x%1,(-x)%1)
def gap(n,V,t):
    return min(dist(w*t) for w in V)-F(1,n)
def poly(vs,h):
    p={0:1}
    for v in vs:
        nxt={}
        for k in range(h+1):
            c=(-1)**k*comb(h,k)
            for a,b in p.items():
                nxt[a+k*v]=nxt.get(a+k*v,0)+b*c
        p={k:b for k,b in nxt.items() if b}
    return p
def powers(vs):
    h=(len(vs)).bit_length()
    data=[]
    for w in vs:
        p=poly([v for v in vs if v!=w],h)
        A=sum(x*x for x in p.values())
        B=sum(x*p.get(a+w,0) for a,x in p.items())
        data.append((A,w,F(A-B,2*A)))
    a,i,E=max(data)
    assert sum(z==a for z,_,_ in data)==1
    hth=F(sum(c*c for c in poly(vs,h).values()),4**h*a)
    print('Z_i', [row[0] for row in data], 'argmax',i,'E',E,'E_h',hth)
    return i,E
def evidence():
    assert powers([1,3,4,5,9])==(4,F(7199,332344))
    assert powers([1,2,4,5,6])==(4,F(14261,134668))
    T=lcm(*range(1,9))
    V=[1,2,3,5,T,2*T,T+2]
    assert gcd(*V)==1 and T==840
    counts=[sum(w%q==0 for w in V) for q in range(2,9)]
    assert min(counts)>=2
    assert powers(V)==(2,F(228397,10933900))
    t=F(1,8)+F(1,4*T)
    assert gap(8,V,t)>0
    print('owners',counts,'strict time',t,'margin',gap(8,V,t))
    W=[1,3,4,7]
    # With M<1/2, maxima occur at opposite-slope collisions.
    c={F(k,u+v) for u,v in combinations(W,2) for k in range(1,u+v)}
    P={t:gap(5,W,t) for t in c}
    assert max(P.values())==0
    print('tight base', W,'safe',sorted(str(t) for t,x in P.items() if x==0))
    for w in W:
        xs=[u for u in W if u!=w]
        assert any(abs(x+y)==w or abs(x-y)==w for x,y in combinations(xs,2))

def small_a_gap(n,a):
    return next(h for h in range((3*n)//2-a+1,2*n-2*a) if gcd(h,a)==1)
def witness(n,W,O,R):
    # Implements the choices in the paper, not a scan of times.
    V={R*w for w in W}|O
    assert n>=32 and len(V)<=n-1 and len(V)==len(W)+len(O)
    assert R in (1,2) and (R==1 and not O and n in W or R==2 and O)
    assert all(0<2*w<=3*n for w in W)
    assert all(0<x and x%2 and 2*x<=n-6 for x in O)
    def done(name,t):
        t=t%1
        g=gap(n,V,t)
        assert 0<t<1 and g>=F(1,8*n*n)
        print('n',n,'R',R,'method',name,'time',t,'margin',g)
        return t
    for b in range(n//2+1,n):
        if b not in W and 2*b not in W:
            return done('free-b', F(1,b) if R==1 else F(b+1,2*b))
    A=sorted(set(range(1,n//2+1))-W)
    # Lower-bound slacks at the base point are multiples of 1/(2nRa).
    for a in A:
        if a==1:
            j=1
            name='a=1'
        elif 8*a<=3*n+4:
            h=small_a_gap(n,a)
            j=(-pow(h,-1,a))%a
            if j%2==0: j+=a
            name='gap-a='+str(a)
        else:
            h=3*a-(1 if a%2==0 else 2)
            if h in W: continue
            j=(-pow(h,-1,a))%a
            if j%2==0: j+=a
            if R==2 and a%2 and a-2 in O:
                if a in O: continue
                j+=a
            name='large-a='+str(a)+'-j='+str(j)
        t=F(j,R*a)+F(1,2*n*R*a)+F(1,8*n*n*R*a)
        return done(name,t)
    raise AssertionError('counting contradiction')
def selected():
    n=60
    W=set(range(1,n+1))
    witness(n,W-{1,3}|{90},set(),1)
    witness(n,W-{22,25}|{89},set(),1)
    witness(n,W-{24,26}|{71},set(),1)
    witness(n,W-{25,27}|{73},set(),1)
    witness(n,W-{25,26,27}, {23,25},2)
    witness(n,W-{25,60},{23},2)
    witness(n,W-{47,60},{27},2)
    witness(n,W-{14,16,21}|{89,90},set(),1)
    # Conditional-size example beyond 11/5. Distinct large primes.
    n=100
    V=set(range(1,n+1))-{40,42}|{123}
    S=max((x+y)//gcd(x,y) for x,y in combinations(V,2))
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    P=[97,89,83]
    assert all(all(p%k for k in range(2,11)) for p in P)
    assert 5*S>11*n and S<3*P[2] and 2*(S-2*P[1])<=n-6
    print('S',S,'P',P)
    witness(n,V,set(),1)
    # Extremal gap inequalities, not a speed-list enumeration.
    for n,a in [(32,12),(36,14),(100,38),(1000,375),(10000,3750)]:
        h=small_a_gap(n,a)
        assert 3*n-2*a<2*h<4*(n-a) and gcd(a,h)==1
        print('gap sample',n,a,h)
if __name__=='__main__':
    evidence()
    selected()
    print('NEON checks PASS')
