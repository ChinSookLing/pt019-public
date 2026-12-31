"""Projected necessary classes of new peaks. No parent solution is supplied."""
from math import gcd
from itertools import combinations
from descent import normmod,crit,choices
from sep import band, words, ceil, floor
from fractions import Fraction as F
def peak_candidates(C,v,N):
    # k before reflection, in Z/v; also record all possible pair peaks.
    m=N-1;T=set();bound={q:0 for q in range(2,v+1) if not v%q}
    for i,j in combinations(C,2):
        g=gcd(i,j);s=(i+j)//g
        h=gcd(g,v); inv=pow(i//g,-1,s)
        for H in range((s+N-1)//N,(s-1)//m+1):
            a0=H*inv%s
            assert 0<a0<s
            # r = va0 mod hs with -gs < Nr < gs
            E=h*s
            R=v*a0%E
            lo=(-g*s-N*R)//(N*E)+1
            hi=(g*s-N*R-1)//(N*E)
            assert hi-lo+1<=(2*g+N*h-1)//(N*h)
            for q in bound:bound[q]+=(hi-lo+1)*q//gcd(q,v//h)
            for ell in range(lo,hi+1):
                r=R+ell*E
                assert N*abs(r)<g*s
                # solve (v/h)t = (r-va0)/(hs) mod g/h
                t0=(r-v*a0)//E*pow(v//h,-1,g//h)%(g//h)
                for z in range(h):
                    t=t0+z*(g//h)
                    a=a0+s*t
                    k,rem=divmod(v*a-r,g*s)
                    assert rem==0 and 0<a<g*s and i*a%(g*s)==g*H
                    assert all(normmod(k*g*s,q)<g*H for q in bound)
                    T.add(normmod(k,v))
    T.discard(0)
    for q in bound:
        assert len({normmod(k,q) for k in T}-{0})<=bound[q]
    return T,bound

def review(inputs):
    data=[0]*8; example=None
    for V in inputs:
        N=len(V)+1
        for v in V:
            if v<2:continue
            C=tuple(x for x in V if x!=v)
            T,bounds=peak_candidates(C,v,N)
            # Independent check using the two opposite orientations, without CRT.
            R=set()
            for i in C:
                for j in C:
                    if i==j:continue
                    S=i+j
                    for a in range(1,S):
                        H=i*a%S
                        if (N-1)*H<S<=N*H and N*normmod(v*a,S)<S:
                            R.add(normmod(round(F(v*a,S)),v))
            assert R-{0}==T
            act=set();O=set()
            old_can=False
            for p,_,_ in words(C,N-1):
                left,right=band(C,p,N)
                if ceil(v*left-1+F(1,N))<=floor(v*right-F(1,N)):
                    old_can=True
            for p,l,r in words(C,N):
                k=round(v*l)
                if v*r-F(1,N)<k<v*l+F(1,N):
                    k=normmod(k,v)
                    if k==0:continue
                    x,y=band(C,p,N-1)
                    if x<=y:O.add(k)
                    else:act.add(k)
            assert act<=T
            K=set(crit(V,v)[3]);P=K&(O|T)
            strict=not choices(N,v,K) and bool(choices(N,v,P))
            data[0]+=1;data[1]+=len(K);data[2]+=len(P)
            data[3]+=int(P<K);data[4]+=int(strict)
            data[5]+=int(not choices(N,v,K));data[6]+=int(not choices(N,v,P))
            data[7]+=int(strict and old_can)
            if example is None and strict:example=(V,v,sorted(K),sorted(O),sorted(T),sorted(P),choices(N,v,P))
    print('project: rows, K size, refined size, shrunk rows, new descents, resistant before/after, old could already return',data)
    print('project: first new row V,v,K,O,T,P,b',example)
