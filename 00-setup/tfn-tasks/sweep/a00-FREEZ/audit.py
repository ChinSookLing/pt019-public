"""Repeatable regression checks. Independent nearest-integer and interval oracles."""
from free import *
from random import Random
from fractions import Fraction as F
from solve import prime,demo

def ok(n,w,a,D):
    k=(2*a*w+D)//(2*D)
    return n*abs(a*w-k*D)>=D

def witness(n,V):
    t=solve(n,V)
    assert t['status']=='PASS'
    p,q=t['numerator'],t['denominator']
    assert 0<p<q and all(ok(n,w,p,q) for w in V)
    return t

def intervals():
    rng=Random(261226)
    checks=0
    for _ in range(1000):
        n=rng.randrange(3,16)
        g=rng.randrange(1,19)
        W=sorted(rng.sample(range(1,21),rng.randrange(1,8)))
        D=n*lcm(g,*W)
        d=D//g
        J=forest(n,D,W)
        l=rng.randrange(d)
        b=min(d,l+rng.randrange(1,16))
        actual=0
        for j in range(g):
            a=l+j*d
            z=b+j*d
            e=cost(D,J,a,z)
            actual+=e
            assert e*D<=cap(D,J,z-a)
            for x in range(a,z):
                checks+=1
                raw=sum(not ok(n,w,x,D) for w in W)
                net=cost(D,J,x,x+1)
                assert 0<=net<=raw and (net==0)==(raw==0)
                for w,r,s in J:
                    assert count(D//w,r,x,x+1)==int(not ok(n,w,x,D))
        assert actual==aggregate(g,D,J,l,b)
        u=rng.randrange(g)
        v=rng.randrange(u+1,g+1)
        assert across(g,D,J,l,u,v)==sum(cost(D,J,l+j*d,l+j*d+1) for j in range(u,v))
        if actual<g*(b-l):
            x,depth=read(g,D,J,l,b)
            assert l<=x%d<b and all(ok(n,w,x,D) for w in W)
    print('1000 exact windows. Independent point checks',checks)
    for _ in range(1500):
        k=rng.randrange(1,40);p=rng.randrange(1,1000)
        x=rng.randrange(-5000,5000);d=rng.randrange(1,1000)
        assert floors(k,p,d,x)==sum((x+j*d)//p for j in range(k))
    print('1500 Euclidean floor-sum checks PASS')

def main():
    assert witness(2,[-7])['denominator']==14
    assert witness(7,[2,6,8,10,13,14])
    rng=Random(19026)
    for n in (46,90,306):
        witness(n,demo(n))
    for n in (46,52,60,66,70,100):
        assert prime(n+1)
        L=12*n*lcm(*(i for i in range(1,2*n+1) if i!=n+1))
        V=[1]+[j*L for j in range(1,n-1)]
        assert oldsolve(n,V)['status']=='OPEN'
        z=witness(n,V)
        assert z['rule']=='half' and z['scale']==L
    print('RISEZ samples plus mediants missed all 6 original families. FREEZ solved all.')
    for n in range(4,105):
        G=rng.randrange(4,10**12)*2
        V=[1,G]+[rng.randrange(G//2,(n-1)*G//2+1)*2 for _ in range(n-3)]
        V=[v*rng.choice([-17,17]) for v in V]
        witness(n,V)
    print('101 perturbed inputs with independent even speeds, signs and rescaling PASS')
    hits=0
    for n in range(6,101):
        h=((n-2)//2).bit_length()-1
        for _ in range(70):
            H=rng.randrange(64,50000)
            A=rng.randint(1,(H-1)//2**h)
            w=2*rng.randrange(1,10**25)+1
            assert sum(not ok(n,w,H+2**i*A,2*H) for i in range(h+1))<=1
            hits+=1
    print('Odd-row tests',hits)
    C,W=chains(); V=C+W
    assert len(set(V))==45 and gcd(*W)==1 and all(w%47 for w in V)
    assert oldsolve(46,V)['status']=='OPEN'
    assert not attempt(46,C,W,6,credit=False)
    z=witness(46,V)
    assert z['core']==5 and z['tail']==40 and z['net_bound'] and not z['plain_bound']
    assert z['numerator']==5469373668173721935847133753563554329187282443
    assert z['denominator']==39724924537261769849837076736408973548820889600
    print('46 chains',z)
    # Arbitrary separated speeds. Force use of a genuine RISEZ core.
    for n in (46,90):
        C=demo(n)
        for r in (1,n//2,n-1):
            N=n+r
            W=[10**13+2*i+1 for i in range(r)]
            p,q,t=attempt(N,C,W,n)
            assert t['plain_bound'] and all(ok(N,w,p,q) for w in C+W)
    print('Six RISEZ attachments to arbitrary large odd speeds PASS')
    # A large common factor. Neither compressed axis is scanned.
    g=10**39+121
    C=[g,2*g,3*g];W=[4*g+1,9*g-1,15*g+5]
    a,d,t=attempt(7,C,W,4)
    assert t['shifts']==g and all(ok(7,w,a,d) for w in C+W)
    print('Simultaneous translated windows',g,'binary steps',t['steps'])
    V=[1,151200,172804,423365]
    assert witness(5,V)['rule']=='dyadic'
    for n in [7,8,10,18,46]:
        G=12*n*lcm(*range(1,2*n+1))
        V=[1]+list(range(G,G+n-3))+[n*G//2+1]
        assert oldsolve(n,V)['status']=='OPEN'
        assert all(not check(n,V,n*u+2,2*n*u) for u in V)
        assert check(n,V,n*G+4,2*n*G)
        assert witness(n,V)['rule']=='dyadic'
    V=[1,1995840,4989605,8981281,9979200]
    assert solve(6,V)['status']=='OPEN'
    assert all(ok(6,w,3,13) for w in V)
    print('Guardrail: current solver OPEN for six runners, witness 3/13',certificate(6,V,3,13))
    intervals()
    import retained
    retained.run()
    print('PASS. Finite checks do not establish the unrestricted conjecture.')
if __name__=='__main__':main()
