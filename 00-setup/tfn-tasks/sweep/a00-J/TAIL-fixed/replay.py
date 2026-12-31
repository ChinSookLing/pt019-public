"""Exact local checks, not a verification of the universal arguments."""
from glue import *
from tail import tight,cap
from rays import allbad
from hashlib import sha256
assert __debug__ and sha256(open('w1_table.csv','rb').read()).hexdigest()=='8e0962481073b142ebd5a0e80fdd31b32f1148dd50cdf668213f0daa328f6cbb'
VV=inputs()
assert len(VV)==len(set(VV))==152
K=[V for V in VV if not fastest(V)]
assert len(K)==7
print('input, PB, misses:',len(VV),len(VV)-len(K),len(K))
def checkblock(V,k):
    G,BB,TT=enumerate_block(V,k)
    N=len(V)+1
    def check(T,n,guards):
        if guards is None:return
        for v in guards:
            T=[J for l,r in T for J in parts(l,r,v,n)]
        assert not T
    b=cover(BB,N-1,k-1);t=lex(TT,N,k,V[-k])
    check(BB,N-1,b);check(TT,N,t)
    return G,BB,TT,b,t
tags=Counter()
for V in VV:
    if len(V)<4 or 3*V[-2]<=V[-1]:continue
    G,BB,TT,b,t=checkblock(V,2)
    P,H,J=records(V)
    assert G and (H,J)==(BB,TT)
    assert {(p,h,y) for p in P for h,y in P[p]}==independent(V)=={(p,h[1],y) for p in G for h,y in G[p]}
    tags[b is not None,t is not None]+=1
assert tags=={(True,True):74,(False,False):13,(True,False):9,(False,True):1}
print('two-tail crosscheck',sum(tags.values()),sorted(tags.items()))
for k in (2,3):
    tested=set()
    for C in sorted({V[:-k] for V in K}):
        if cap(len(C)+k,k) is None:
            assert (C,k)==((1,3),3)
            print('special cut w<45',C)
        leaves,J=tight(C,k)
        assert sorted(leaves)==sorted(V for V in K if V[:-k]==C)
        tested.update(leaves)
        print('unbounded',k,C,cap(len(C)+k,k),'node counts',J,'misses',[V[-k:] for V in leaves])
    assert len(tested)==7
for V in K:
    C=V[:-2];g=V[-1]-V[-2]
    lo,hi,missing=allbad(C,g)
    assert not missing
    print('ray',C,g,'finite part',lo,hi,'misses',missing)
    for k in (2,3):
        G,BB,TT,b,t=checkblock(V,k)
        assert G and (k==2 or t)
        p=next(iter(G));h,y=next(iter(G[p]))
        u,x,j=G[p][h,y]
        print('V',V,'tail',k,'guards',b,t,'cert',p,h,y,u,x,j)
        if V==(1,4,5,6,7,11):
            print('remaining',BB,TT)
            if k==3:assert b==(2,6) and t==(2,6,7)
            else:assert b is t is None
print('extra beta cover',cover(enumerate_block((1,4,5,6,7,11,13),4)[1],7,3))
def ratio3(n):
    N=n+2;m=N-1
    V=tuple(range(1,n))+(n+1,4*n)
    W=tuple(v-(v+1)//3 for v in V)
    u=F(3*n,(n+1)*(2*n+3)); t=F(1,N)
    assert W[0]==W[1]==1 and safe(W,u,m) and safe(V,t,N)
    assert all(floor(v*t)==floor(w*u) for v,w in zip(V,W))
    assert V[-1]>3*V[-2]
    print('accelerated',N,u,t,'minima',min(phase(w,u) for w in W),min(phase(v,t) for v in V))
for n in (210,420):ratio3(n)
print('TAIL TEST')
