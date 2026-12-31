"""LASTZ tests. Independent winding and integer oracles. No third-party imports."""
from math import lcm, gcd
from itertools import product
from fractions import Fraction as F
from random import Random
from last import left,shifted,solve,mass,sector
from solve import prime

def ok(n,w,a,D):
    return n*abs(a*w-((2*a*w+D)//(2*D))*D)>=D

def prefix():
    # Direct pointwise counts; no meter or ticket code used.
    n=6;V=[1,3,4,5,9]
    actual=[]
    for k in range(1,n-1):
        m=k+1
        D=n*m*lcm(*V)
        C=V[:k];W=V[k:]
        for z in product(*(range(v) for v in C)):
            def box(d):
                return max((d*j+1)*(D//(d*v)) for j,v in zip(z,C)),min((d*j+d-1)*(D//(d*v)) for j,v in zip(z,C))
            lo,hi=box(m)
            if lo>hi:continue
            a,b=box(n)
            cnt=gain=0
            for i,w in enumerate(W):
                cnt+=sum(not ok(n,w,x,D) for x in range(a,b+1))
                gain+=max([0]+[sum(min(x%p,(-x)%p)<D//(n*w) for x in range(a,b+1)) for v in W[:i] for p in [D//gcd(w,v)]])
            actual.append((k,lo,hi,a,b,cnt,gain))
            assert b+1-a+gain<=cnt
    assert actual==[(1,1080,1080,360,1800,2061,158),(2,1440,1800,1260,1980,795,0),
      (3,1800,1890,1680,1980,332,0),(3,2430,2520,2340,2640,332,0),
      (4,2376,2430,2340,2475,136,0),(4,2970,3024,2925,3060,136,0)]
    print('Independent prefix reconstruction',actual)
    for x in range(1,1081):
        if all(ok(6,v,x,2160) for v in V):assert x==360
    assert mass(n,V,5)[0]==(9,3,2,2)
    z=solve(n,V)
    assert z['row']==5 and z['numerator']==1 and z['denominator']==6
    print('Exchange',z)

def band46(t):
    H=13*59
    small=[1,2]
    high=[(46*H//13)*(j+59*u)+1 for j,u in zip([55,52,49,46,43],t)]
    blocked={1,58,29,30,*range(3,18)}
    labels=[a for a in range(1,59) if a not in blocked and a!=2]
    core=[H+((-pow(a,-1,59))%59) for a in labels]
    return small+sorted(core)+sorted(high)

def bands():
    for t in [[0]*5,[10**60,10**9,7,0,15]]:
        V=band46(t)
        assert len(set(V))==45
        N,H,q,A=46,13*59,59,13
        assert shifted(N,V,q,H,A)==(57,[2])
        p=2*N*H+A;D=N*H*q
        good=[a for a in range(1,q) if all(ok(N,v,N*H*a+A,D) for v in V)]
        assert good==[2]
        print('46 unit shift',len(str(max(V))),'digits; budget 57/58, label 2, time',F(p,D))
    for q in range(5,200):
        if not prime(q):continue
        n=q-1; H=n*q
        V=[1]+[H+j for j in range(2,q-1)]
        assert shifted(n,V,q,H,1)==(q-1,[])
        assert all(any(not ok(n,v,n*H*a+1,n*H*q) for v in V) for a in range(1,q))
        assert all(ok(n,v,1,n) for v in V)
        V[0]=H+1
        assert shifted(n,V,q,H,1)==(q-2,[1])
    print('Strict quota boundary tested for primes 5..199')

def random_tests():
    rng=Random(1227)
    probes=wins=total=0
    for _ in range(800):
        n=rng.randrange(3,24)
        q=rng.randrange(n+1,(3*n)//2+1)
        H=rng.randrange(1,80);A=rng.randrange(n*H)
        V=[w for w in range(1,490) if gcd(q,w)==1]
        V=rng.sample(V,n-1)
        for w in V:
            labels={(a*w+A*w//(n*H))%q for a in range(1,q) if not ok(n,w,n*H*a+A,n*H*q)}
            assert labels==left(n,q,H,A,w)
            probes+=q-1
        b,r=shifted(n,V,q,H,A)
        assert r==[a for a in range(1,q) if all(ok(n,w,n*H*a+A,n*H*q) for w in V)]
        assert len(r)>=q-1-b
        d=rng.randint(2,5*n)
        (c,z,t,g),ans=mass(n,V,d)
        for a in range(d):
            m=n-1
            C=[v for v in V if not ok(m,v,a,d)]
            if len(C)>1:continue
            if len(C)==0 or ok(n,C[0],a,d):
                assert ans;continue
            w=C[0]
            L=max((n*(a*v//d)+1)*F(1,n*v) for v in V if v!=w)
            R=min((n*(a*v//d)+n-1)*F(1,n*v) for v in V if v!=w)
            k=(2*a*w+d)//(2*d)
            if L<=F(n*k-1,n*w) or F(n*k+1,n*w)<=R: assert ans
        assert (g<=0 or ans)
        if ans:
            wins+=1
            assert all(ok(n,w,ans[0],ans[1]) for w in V)
        total+=d
    print('Random shifted individual labels',probes,'grid anchors',total,'successful grids',wins)

def main():
    prefix()
    bands()
    random_tests()
    for V in [[1,2,3,4,5,7,12],[1,3,4,5,7,11,18],[2,6,7,8,10,13,14],[1,1995840,4989605,8981281,9979200],[-5,15,20,25,-45]]:
        n=len(V)+1;r=solve(n,V)
        assert r['status']=='PASS' and all(ok(n,v,r['numerator'],r['denominator']) for v in V)
        print('Input',V,'time',F(r['numerator'],r['denominator']),'by',r['rule'])
    for n in [5,6,8,13,46]:
        L=lcm(*range(1,4*n+1))
        V=[1]+[L*i for i in range(1,n-1)]
        assert solve(n,V)['status']=='OPEN'
        assert all(ok(n,v,n*L+2,2*n*L) for v in V)
    print('Guardrail for the finite LASTZ search, rescued by FREEZ. PASS')
if __name__=='__main__':main()
