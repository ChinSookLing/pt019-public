"""Independent check via intersections of closed allowed intervals. Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import lru_cache

def d(t):
    r=t%1
    return min(r,1-r)
@lru_cache(None)
def ok(v,z):
    return [((a+z)/v,(a+1-z)/v) for a in range(v)]
def both(A,B):
    out=[]
    a=b=0
    while a<len(A) and b<len(B):
        l,r=A[a]; x,y=B[b]
        if max(l,x)<=min(r,y): out.append((max(l,x),min(r,y)))
        if r<=y:a+=1
        if r>=y:b+=1
    return out
def allowed(V,z):
    S=[(F(0),F(1))]
    for v in V:S=both(S,ok(v,z))
    return S
def meet(A,B,t,rev=()):
    for T in (t,t+1):
        C=both(A,[(T-r,T-l) for l,r in reversed(B)])
        if not C:continue
        for v,z in rev:
            # Both deleted rows must also accept x-y = 2x-T.
            C=both(C,[((T+s+l)/2,(T+s+r)/2) for s in (-1,0) for l,r in ok(v,z)])
        if C:
            x=C[0][0]
            return x,T-x
def ap(n):
    return list(range(1,n))
cases=[ap(n) for n in range(5,11)]+[[1,3,4,7],[1,3,4,5,9],[1,2,3,4,5,7,12],[1,4,5,6,7,11,13]]+[ap(n) for n in range(11,15)]+[[i for i in ap(n) if i!=n-2]+[2*(n-2)] for n in (14,20)]
ref=[(7,0,0,5,4),(5,5,0,2,2),(6,9,6,14,6),(6,15,6,10,4),(6,22,7,18,6),(5,31,14,20,4),(3,3,1,5,4),(3,7,1,4,2),(5,16,6,9,4),(3,18,8,13,4),(6,39,37,44,10),(5,50,18,28,4),(6,60,58,65,12),(6,72,37,51,6),(5,73,37,51,6),(8,163,95,110,8)]
def trial(V):
    N=len(V)+1; z=F(1,N); b=F(1,N-1)
    full=allowed(V,z)
    assert full and all(l==r for l,r in full)
    targets=[l for l,r in full]
    X={i:allowed([h for h in V if h!=i],b) for i in V}
    edge=set()
    for i in V:
        assert X[i] and not both(X[i],ok(i,z))
        for l,r in X[i]:
            assert round(i*l)==round(i*r)
            for sign in (-1,1):
                t=((round(i*l)+sign*z)/i)%1
                if min(d(w*t) for w in V)>=z:edge.add(t)
    assert edge==set(targets)
    pins=[]; fe=[]; old=[]; adapt=[]; raw=[]
    for i,j in combinations(V,2):
        A=both(X[i],ok(j,2*z));B=both(X[j],ok(i,2*z))
        if not A:pins.append((i,j))
        if not B:pins.append((j,i))
        if A and B:fe.append((i,j))
        for t in targets:
            for a,b1,rev,out in [(A,B,(),old),(X[i],X[j],((i,z),(j,z)),adapt),(X[i],X[j],(),raw)]:
                wit=meet(a,b1,t,rev)
                if wit is None:continue
                x,y=wit
                assert (x+y)%1==t
                if out is not raw:
                    assert d(i*y)-d(i*x)>=z and d(j*x)-d(j*y)>=z
                out.append((i,j,t,x,y))
    def pack(L):return {(i,j) for i,j,*_ in L}
    assert pack(old)<=pack(adapt)<=pack(raw)
    if V==ap(N) and N<=6:
        print('pins',pins,'old feasible',fe)
        for L,name in [(raw,'raw'),(adapt,'adaptive')]:
            for i,j,t,x,y in L:
                if t<=F(1,2):print(name,i,j,t,x,y,'gaps',d(i*y)-d(i*x),d(j*x)-d(j*y))
    if V==ap(N) and N>=12:assert set(pins)=={(i,2*i) for i in V if 2*i<N}
    return (len(pins),len(fe),len(pack(old)),len(pack(raw)),len(targets)),len(pack(adapt)),len({t for i,j,t,x,y in adapt})
if __name__=='__main__':
    print('No. N pins feasible5 reach5 raw targets reachAdaptive targetsAdaptive')
    for k,V in enumerate(cases):
        r,m,nt=trial(V)
        print(k+1,len(V)+1,*r,m,nt)
        assert r==ref[k]
def details():
    for n,i,j,x,y in [(5,1,3,F(13,15),F(1,3)),(6,1,4,F(9,10),F(4,15))]:
        z=F(1,n);b=F(1,n-1)
        assert min(d(h*x) for h in ap(n) if h!=i)>=b
        assert min(d(h*y) for h in ap(n) if h!=j)>=b
        gap=(d(i*y)-d(i*x),d(j*x)-d(j*y))
        assert min(gap)>=z and (x+y)%1==z
        assert min(d(h*(x+y)) for h in ap(n))==z
        print('AP witness',n,'x,y',x,y,'gaps',*gap,'sum',(x+y)%1)
    x,y=F(1,9),F(9,25)
    for v in ap(6):
        if v!=1:assert d(v*x)>=F(1,5)
        if v!=3:assert d(v*y)>=F(1,5)
    assert min(d(3*x),d(y))>=F(1,3)
    print('odd denominators',x,y,'4 blocks',d(4*(x+y)),d(4*(x-y)))
    assert max(d(4*(x+y)),d(4*(x-y)))<F(1,6)
    print('AP8 x=3/7, left/right',[(str(t),[h for h in ap(8) if d(h*t)<F(1,8)]) for t in (F(23,56),F(25,56))])
def edgecheck():
    cnt=0;multi=0
    for V in cases:
        n=len(V)+1;b=F(1,n-1);z=F(1,n)
        for t,_ in allowed(V,z):
            signs=[[h for h in V if (s*h*t)%1==z] for s in (1,-1)]
            assert all(signs)
            if sum(map(len,signs))>2:multi+=1
            g=t.denominator//n
            assert t.denominator==n*g
            for s in (1,-1):
                A,P=signs[::s]
                if len(A)>1:continue
                u=A[0];v=min(P)
                if max(V)*g>(n-1-g)*v:continue
                x=t-s*(b-z)/v
                assert d(u*x)<z and min(d(h*x) for h in V if h!=u)>=b
                assert (round(u*x)+s*z)/u==t
                cnt+=1
                break
            else:raise AssertionError((V,t))
    print('E sufficient condition, points',cnt,'including multiple active',multi)
def unpin():
    # For each AP source i and non-double target j the proof supplies a child x.
    total=0
    for n in list(range(12,43))+[64,97,128]:
        m=n-1
        for i in range(1,n):
            if 3*i<=m: a,b=2,3*n
            elif 2*i<=m:a,b=1,2*m
            else:a,b=0,1
            den=i*b
            witnesses=set()
            for k in range(i):
                if gcd(k,i)!=1:continue
                for s in (-1,1):
                    num=k*b+s*a
                    for j in range(1,n):
                        if i==j:continue
                        r=(j*num)%den; r=min(r,den-r)
                        assert m*r>=den
                        if n*r>=2*den:witnesses.add(j)
            assert witnesses==set(range(1,n))-{i,2*i}
            total+=len(witnesses)
    print('AP directed non-pins exhibited',total)
def threshold(n,v,w,strict=False):
    g=gcd(v,w);m=n-1
    lo=g*(-(-(v+w)//(m*g)))
    assert m*(lo-g)<v+w<=m*lo
    if strict:
        lo=g*(1+(v+w)//(m*g))
        assert m*(lo-g)<=v+w<m*lo
    return F(2*v*w-v-w,n*lo-(v+w))
def family():
    count=0
    for n in list(range(8,42,2))+[64,100]:
        m=n-1;a=(m-1)//2;b=m-a;H=2*a*b
        for R in [1,2,10**12+17]:
            L=n*(m*R-1)
            C=[1]+[j*L for j in range(1,m-1)]
            assert len(C)==n-2
            x=F(n+1,n*m);z=F(1,n)
            assert min(d(h*x) for h in C)==F(1,m)
            assert max(threshold(n,v,w) for v in C for w in C)==H*L-m
            tplus=max(threshold(n,v,w,True) for v in C for w in C)
            assert tplus<H*L-m
            alt0=(F(-(-L//m))+F(1,m-1))/L
            assert min(d(h*alt0) for h in C)>F(1,m)
            B=H*L-m
            alt1=[(round(B*alt0)+s*z)/B for s in (-1,1)]
            assert max(min(d(h*q) for h in C+[B]) for q in [alt0]+alt1)>=z
            if n==8 and R==2:
                assert tplus==593==threshold(n,416,520,True)
                assert alt0==F(7,48) and d(B*alt0)==F(1,48)
                assert min(d(h*alt0) for h in C)==F(7,48)
                assert alt1==[F(2903,19912),F(2905,19912)]
                assert all(min(d(v*q) for v in C+[B])>=z for q in alt1)
                print('strict threshold',tplus,'other child',alt0,'edges',*alt1)
            for B in (H*L-m,H*L-m+1,H*L-1,H*L+m*m):
                x=F(n+1,n*m)
                if B==H*L-m+1:
                    goal=F(n,m*(m-1))
                    x=(round(L*goal+F(2,m))-F(2,m))/L
                    assert min(d(h*x) for h in C)>=F(1,m)
                k=round(B*x)
                assert d(B*x)<z
                if B in (H*L-m,H*L+m*m):assert B*x-k==F(1,n*m)
                ts=[(k+s*z)/B for s in (-1,1)]
                bad=[[h for h in C+[B] if d(h*t)<z] for t in ts]
                if B>H*L-m:assert [] in bad
                if B==H*L-m:assert bad==[[a*L],[b*L]]
                if B==H*L+m*m:assert bad==[[],[]]
                for t,h in zip(ts,[a*L,b*L]):
                    if B in (H*L-m,H*L+m*m):assert d(t*h)-z==F(B-H*L,B*n*m)
                if B==H*L-m:
                    alt=x+F(-(-L//(m*m)),L)
                    assert min(d(h*alt) for h in C+[B])>=z
                if n==8 and R==2:print('boundary',n,'L',L,'B',B,'x',x,'bad',bad,'edges',*ts)
                count+=1
    print('boundary lists',count)
def detTest():
    import random
    rng=random.Random(61224)
    count=bothbad=empty=0
    for n in range(5,14):
        for _ in range(45):
            V=sorted(rng.sample(range(1,6*n+1),n-1))
            B=V[-1];C=V[:-1];z=F(1,n);y=F(1,n-1)
            bound=max(threshold(n,v,w) for v in C for w in C)
            tightbound=max(threshold(n,v,w,True) for v in C for w in C)
            for l,r in allowed(C,y):
                for x in sorted({l,(l+r)/2,r}):
                    if d(B*x)>=z:continue
                    count+=1
                    k=round(B*x); L=(k-z)/B;R=(k+z)/B
                    left=[v for v in C if d(v*L)<z]
                    right=[w for w in C if d(w*R)<z]
                    assert not set(left).intersection(right)
                    if B>bound:
                        empty+=1
                        assert not left or not right
                    if left and right:
                        bothbad+=1
                        if B>tightbound:assert l==r
                    for v in left:
                        for w in right:
                            a=round(v*L);b=round(w*R);c=v*b-w*a
                            assert c%gcd(v,w)==0 and (n-1)*c>=v+w and B*(n*c-v-w)+v+w<=2*v*w
                            assert B<=threshold(n,v,w)
    print('local trials with deleted row failing',count,'both blocked',bothbad,'screen clears',empty)
if __name__=='__main__':
    details();edgecheck();unpin();family();detTest()
