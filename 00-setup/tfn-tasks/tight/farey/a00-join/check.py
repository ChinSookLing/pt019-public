"""Offline exact checks for PT019-FAREY-A00-JOIN. Python 3.9+."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from random import Random

def safe(n, v, t):
    a, d = t.numerator, t.denominator
    return 0 < a < d and all(n * min(a*y % d, -a*y % d) > d for y in v)

def pick(n, small, D):
    mult = [0] * n
    for b in range(1, n):
        if 2*b >= D:
            break
        mult[b] = min((v//b for v in small if v%b == 0), default=0)
        z0 = F(1,mult[b]) if mult[b] else F(0)
        if 2*b+n*z0 < D:
            return b,z0
    raise AssertionError((n,small,D))

def sample(n,small,T,D):
    b,z0 = pick(n,small,D)
    c = F(2*T+n,2)
    k = (c*z0/n + F(1,2))//1
    z = n*(2*k+1)/(2*c)
    assert z0 < z <= z0+n/c and 2*b+n*z < n
    t = (int(b != 1) + z/n)/b
    assert safe(n,small,t) and safe(n,range(T,T+n+1),t)
    return b

def anchors():
    rows=doubles=0
    for n in range(3,201):
        for D in [F(n), F(3*n,5)]:
            both=set()
            for v in range(1,n):
                rows+=1
                choices=[v//b for b in range(1,v+1)
                         if v%b == 0 and 2*b < D <= 2*b+F(n*b,v)]
                assert len(choices) <= (1 if D==n else 2)
                if len(choices)==2:
                    mp,m=choices
                    assert m+1==mp and m<=3 and v%(m*mp)==0
                    assert mp*D-n<=2*v<m*D
                    both.add(v)
                    doubles+=1
            assert len(both) < 3*(n-D)/8+3
    print("small rows checked",rows,"double obstructions",doubles)
    full=0
    for n in range(4,15):
        for r in range((n-1)//2):
            for L in combinations(range(1,n),r):
                sample(n,L,2*n*n,F(n))
                full+=1
    print("B exhaustive slow subsets N=4..14",full)
    rng=Random(2897)
    for mode in ['A','B']:
        cnt=bmax=0
        for n in (30,40,64,100,200,400,1000,2001):
            r=(3*n//20-4) if mode=='A' else ((n-1)//2-1)
            D=F(3*n,5) if mode=='A' else F(n)
            for i in range(52):
                if i==0:
                    L=range(1,r+1)
                elif i==1:
                    L=[1]*r
                elif i%2:
                    L=rng.sample(range(1,n),r)
                else:
                    L=[rng.randrange(1,n) for _ in range(r)]
                T=(2*n if mode=='A' else 2*n*n)+[0,1,n,10**60+11][i%4]
                bmax=max(bmax,sample(n,L,T,D))
                cnt+=1
        print(mode,"boundary cases",cnt,"largest chosen b",bmax)

def recur(n,events):
    # events: frequency, whether merged, fraction p.
    ev=sorted(events)
    freq=[e[0] for e in ev]
    R=128*n*n
    beta=1-F(9,4*n)
    eps=F(1,120*n)
    alpha=F(9,4*n-9)
    assert len(ev)<n and sum(p for f,h,p in ev if h)<=F(17,20)
    D=[F(1)]
    T=[1+eps]
    l=[0]
    uses=[0]*len(ev)
    base=F(0)
    for i,(f,h,p) in enumerate(ev):
        assert f>=80 and (h or 0<p<=F(2,n))
        j=bisect_right(freq,f//R,0,i)
        assert 100*(l[i]-l[j]+int(not h))<=n
        if h:
            drop=F(9,8)*p
            base+=drop
        else:
            drop=alpha*(D[j]-D[i])
            for a in range(j,i):
                uses[a]+=1
        D.append(D[i]-drop)
        assert D[-1]>=F(1,52)
        l.append(l[i]+int(not h))
        T.append(T[i]-F(81,80)*p*T[j])
        assert T[-1]*D[i]>=T[i]*(1 if h else beta)*D[-1]
    assert 100*max(uses,default=0)<=n
    assert 1-D[-1] <= base+(1-D[-1])/40
    assert T[-1]-eps > F(1,520)-eps > 0
    return len(ev),sum(uses)

def stress():
    assert 400**100 < 10*391**100
    cnt=steps=charges=0
    for n in (100,200,400,500,800):
        R=128*n*n
        for w in (1,n//100):
            powers=[80*(R+1)**i for i in range((n+w-1)//w)]
            for heavy in (1,3,11):
                for pos in ('first','mixed','last'):
                    events=[(2*powers[i//w],False,F(2,n)) for i in range(n-1-heavy)]
                    for i in range(heavy):
                        idx={'first':0,'mixed':(i+1)*len(powers)//(heavy+1),'last':-1}[pos]
                        events.append((powers[idx]*(3 if pos=='last' else 1),True,F(17,20*heavy)))
                    a,b=recur(n,events)
                    cnt+=1
                    steps+=a
                    charges+=b
    print("recurrences",cnt,"steps",steps,"later mentions",charges)

def width(n,s):
    y=sorted(s)
    return max((bisect_right(y,128*n*n*u)-i for i,u in enumerate(y)),default=0)

def stress_family(n):
    w=n//100
    m=n-3-40*w
    K=lcm(*range(1,2*n+1))*480*n*n
    R=128*n*n
    B=1+100*R*n*n
    W=(n+1)*K*B**20
    S=[(n+1)*K*(1+4*n*j)*B**i for i in range(41) if i!=20 for j in range(w)]
    S+=[n*W]
    C=[W+i for i in range(m)]
    v=[1]+S+C
    assert len(v)==len(set(v))==n-1 and min(S)>240*n*n
    assert width(n,S)==w and width(n,S+C)>=m+1
    assert (n+1)*K==min(S+C)
    assert all(min(S+C)%q==0 for q in range(1,2*n+1))
    assert W%min(S+C)==0
    p=F(4,n)+F(11,20)
    lam=2*W+n
    assert min(S)<lam<max(S) and p<=F(17,20)
    assert F(2*m,n)-p-F(80*m,W)-p*F(40*n,lam)>F(1,2)
    ev=[(x,False,F(2,n)) for x in S]+[(lam,True,p)]
    recur(n,ev)
    t=F(1,2)+F(1,4*n)+F(1,4*n*K)
    z=n*(2*t-1)
    assert F(1,2)<z<F(11,20) and n%2==0 and safe(n,v,t)
    center_phase=F(lam,2)*z/n
    assert 2*min(center_phase%1,-center_phase%1) <= p
    t2=F(1,2)+F(1,4*n)+F(2+n//4,4*n*K)
    z2=n*(2*t2-1)
    assert F(1,2)<z2<F(11,20) and safe(n,v,t2)
    center_phase=F(lam,2)*z2/n
    assert 2*min(center_phase%1,-center_phase%1) > p
    print("mixed N",n,"cluster",m,"single",len(S),"s(all)",width(n,S+C),"s(S)",width(n,S),"maxBits",max(v).bit_length())

def blocked(n):
    assert n%6==0 and n>=18
    W=4*n*lcm(*range(1,2*n+1))
    b=n-3
    v=[1]+[W+i for i in range(b)]+[n*W]
    assert len(set(v))==n-1 and W>10*n*n
    assert all(W%q==0 for q in range(1,2*n+1))
    assert all((W//q)*(n-q)>=n for q in range(2,n))
    assert F(1,2*b)+F(3*(b-1),8*n*b)<F(1,n)
    count=0
    for x in range(3,n):
        if gcd(x,b)==1:
            j=(-pow(x,-1,b))%b
            assert x>=4 and gcd(j,b)==1
            assert len({j*y%b for y in v[1:-1]})==b
            count+=1
    t=F(1,2)+F(1,4*n)+F(n-1,4*n*W)
    assert F(1,2)<n*(2*t-1)<F(11,20) and safe(n,v,t)
    print("blocked N",n,"b",b,"all labels",count,"strict at b=2")

def phases():
    for m in (4,12,30):
        n=3*m
        T=100*n*n+1
        assert T>n*m
        for j in range(1,m):
            assert F(min(j,m-j),m)-F(j,2*n*m)>F(2,n)
    print("local disjointness 3 families")

def stride(n,b):
    assert n>=100 and 20*b<=3*n
    g=(20*n+10)*b
    # All standard slow rows except b and the largest two. Three prescribed
    # fast rows of nonzero common residue; also verify the entire progression.
    L=[v for v in range(1,n-2) if v!=b]
    y0=160*g*n+17
    C=[y0,y0+g*(n//2),y0+g*n]
    assert len(L+C)==n-1
    lam=F(2*y0+g*n,2)
    done=0
    for x in range(n-b,n):
        if gcd(x,b)!=1: continue
        j=0 if b==1 else (-pow(x,-1,b))%b
        lo=(j+F(1,2*n))/b
        hi=(j+F(11,20*n))/b
        a=-((-lo*g)//1)
        assert lo<=F(a,g) and F(a,g)+F(1,2*n*g)<=hi
        h=F(a*y0,g)
        k=(h+F(1,2))//1
        w=(k+F(1,2)-h)*n*g/lam
        assert 0<w<F(1,2)
        t=(a+w/n)/g
        assert lo<t<hi and safe(n,L,t)
        assert safe(n,range(y0,y0+(n+1)*g,g),t)
        done+=1
    print("stride N",n,"b",b,"g",g,"span",g*n,"labels",done)


def cuts(a,l,p):
    # Forbidden times in normalized u in (0,1): norm(a+l*u)<=p/2
    for k in range(a//1-1,(a+l)//1+2):
        left=max(0,(k-p/2-a)/l)
        right=min(1,(k+p/2-a)/l)
        if left<right:
            yield left,right

def length_free(parts):
    right=0
    used=F(0)
    for a,b in sorted(parts):
        if b>right:
            used+=b-max(right,a)
            right=b
    return 1-used

def actual(n):
    b=3*n//20
    T=1600*n
    S=[240*n*n+100*n*i for i in range(n//100)]
    L=[v for v in range(1,n//3+1) if v!=b]
    C=range(T,T+n-1-len(L)-len(S))
    assert len(C)+len(L)+len(S)==n-1 and b not in L and width(n,S)==n//100
    c=F(2*T+n,2)
    p=F(2*b,n)+F(11,20)
    assert p==F(17,20)
    low=F(1,520)-F(1,120*n)
    tests=[]
    for x in range(n-b,n):
        if gcd(x,b)!=1: continue
        j=0 if b==1 else (-pow(x,-1,b))%b
        t0=(j+F(1,2*n))/b
        dt=F(1,20*n*b)
        def all_cuts(v):
            return [i for y in v for i in cuts(y*t0,y*dt,F(2,n))]
        assert all_cuts(L)==[]
        tail=all_cuts(S)
        real=length_free(tail+all_cuts(C))
        merged=length_free(tail+list(cuts(c/(2*n),c/(20*n),p)))
        assert real>=merged>low
        tests.append((merged,real))
    print("actual N",n,"labels",len(tests),"min merged ppm floor",min(a for a,v in tests)*10**6//1,
          "min original ppm floor",min(v for a,v in tests)*10**6//1)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("assertions required")
    anchors()
    stress()
    phases()
    for n in (18, 402, 600, 1200):
        blocked(n)
    for n in (400,800,1200):
        stress_family(n)
    for n in [100,400,800,1200]:
        stride(n,3*n//20)
    for n in (100,200,400):
        actual(n)
    print("ALL OK")
