"""Small direct checks only. No enumeration from here enters the selector."""
from forest import *
from random import Random
from itertools import combinations
def check(N,w,u,v,L,R,q,a):
    def veto(x,k):return not w<=x*(N*k+1)%(N*w)<=(N-1)*w
    P=list(runs(N,w,u,L,R))
    assert sorted(k+step*j for k,step,n in P for j in range(n))==[k for k in range(L,R) if veto(u,k)]
    assert common(N,w,u,v,L,R)==sum(veto(u,k) and veto(v,k) for k in range(L,R))
    assert cycle(N,w,u,v,a,q)==sum(veto(u,k) and veto(v,k) for k in range(a,w,q))
    assert cycle(N,w,u,u,a,q)==sum(veto(u,k) for k in range(a,w,q))
def checks():
    z=0
    for N in range(2,7):
        for w in range(1,8):
            for u in range(1,8):
                for v in range(1,8):
                    for L,R in combinations(range(w+1),2):
                        check(N,w,u,v,L,R,1,0);z+=1
    print('grid',z)
    r=Random(314)
    for i in range(10000):
        N=r.randint(2,20);w=r.randint(1,300);v=r.randint(1,400);u=r.randint(1,400)
        L=r.randrange(w);R=r.randint(L+1,w)
        step=gcd(w,r.randint(1,w));a=r.randrange(step)
        check(N,w,u,v,L,R,step,a)
    print('random',10000)
    for i in range(300):
        w=r.choice((2,4,6,10,12,15,25,28,49,54,70,105))
        V=tuple(sorted({1,w,*(r.randrange(2,250) for _ in range(r.randrange(2,12)))}))
        N=len(V)+1
        F=maxforest(edges(N,V,w,0,w))
        hits=coset_recover(V,w)
        direct=0
        for k in range(w):
            S={v for v in V if not w<=(v*(N*k+1))%(N*w)<=(N-1)*w}
            direct+=len(S)-sum(u in S and v in S for _,u,v in F)
        assert bool(hits)==(direct<w)
    print('coset trees',300)
    for bits in (64,512,2048):
        w=1<<bits;N=7;V=(1,w,*[1+j*N*w for j in range(1,5)])
        hit=coset_recover(V,w)
        assert hit and accept(V,*hit)
        print('power',bits,'witness bits',tuple(x.bit_length() for x in hit))
    V=(35,134,144,182,216,230)
    a=solve(V)
    assert a[:8]==(36,245,35,5,0,17,7,8)
    print('earlier example',a)
    V2=tuple(-15*v for v in V)
    assert solve(V2)[:2]==(36,3675)
    N=7;d=N-1;T=6
    V=tuple((1 if i<2 else 2*N+1)*T**d+T**i for i in range(d))
    assert all(solve(V,p) is None for p in (1,2,4))
    assert accept(V,1,2*T**d)
    print('forest MISS, known witness',V,1,2*T**d)
if __name__=='__main__':checks()
