"""A00 | Python >=3.9, exact arithmetic. Independent of the two seat programs."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

def units(b):
    return [x for x in range(b) if gcd(b,x)==1]

def safe(n,V,a,q,strict=False):
    return all(n*min(a*v%q,(-a*v)%q) >= q+int(strict) for v in V)

def holes(n,V):
    return {b:min(y for y in V if y%b==0)//b for b in range(1,n) if b not in V}

def unfilled(n,m):
    return [b for b,h in m.items() if h*(n-b)>=n]

def grid(n,V):
    return any(safe(n,V,a,q) for q in range(n+1,2*n+1) for a in units(q) if 2*a<=q)

def entries(n,V,m):
    for b in unfilled(n,m):
        for j in units(b):
            if safe(n,V,n*m[b]*j+1,n*m[b]*b):
                yield b,j

def front(n,w):
    V=tuple(range(7,2*n,2))+(w,n*w)
    assert len(V)==n-1 and gcd(*V)==1 and max(V)>(n-1)*min(V)
    assert all(w%q==0 for q in range(1,2*n+1))
    m=holes(n,V)
    assert list(m)==unfilled(n,m) and min(m)==1
    assert all(w%(h*b)==0 for b,h in m.items())
    seen=0
    for b,h in m.items():
        if 2*b>=n:
            continue
        for x in range(n-b,n):
            if gcd(b,x)!=1:
                continue
            j=(-pow(x,-1,b))%b
            lo=F(2*n*j+1,2*n*b)
            hi=F(n*x*j+n-b,n*x*b)
            # All odd rows up to 2n-1, r=1. Check actual open t-bands.
            arcs=[]
            for y in V[:-2]:
                if y>=n and (j*y+1)%b==0:
                    k=(j*y+1)//b
                    arcs.append((F(n*k-1,n*y),F(n*k+1,n*y)))
            t=lo
            for left,right in sorted(arcs):
                if left<t<right:
                    t=right
            assert t>hi
            seen+=1
    b=n-1
    z=F(b*(n+2),n*w)
    assert b*m[b]==w and F(1,m[b])<z<F(1,b-1)
    t=F(1,b)+F(n+2,n*n*w)
    assert t==(1+z/n)/b and safe(n,V,t.numerator,t.denominator,True)
    if n==7:
        assert not list(entries(n,V,m)) and not grid(n,V)
        print("N=7",V,"m",m,"front",seen,"strict",t)
    return seen

def sweep(n,V,lo,hi):
    while lo<=hi:
        a,q=lo.numerator,lo.denominator
        t=lo
        for y in V:
            h,r=divmod(y*a,q)
            if n*min(r,q-r)<q:
                t=max(t,F(n*(h+(2*r>q))+1,n*y))
        if t==lo:
            assert safe(n,V,a,q)
            return True
        lo=t
    return False

def check54():
    samples=[tuple(map(int,s.split())) for s in Path("sample54.txt").read_text().splitlines()]
    assert len(set(samples))==len(samples)==54
    totals=[0]*5
    for V in samples:
        n=len(V)+1
        m=holes(n,V)
        assert gcd(*V)==1 and max(V)>max(2*n,(n-1)*min(V))
        assert any(v%n==0 for v in V) and list(m)==unfilled(n,m) and m
        assert not grid(n,V) and not list(entries(n,V,m))
        ok={}
        for b in m:
            ok[b]=[]
            for x in range(n-b,n):
                if gcd(x,b)>1:
                    continue
                j=(-pow(x,-1,b))%b
                zl=max(F(1,m[b]),F(int(2*b<n),2))
                if sweep(n,V,(j+zl/n)/b,(j+F(n-b,n*x))/b):
                    ok[b].append(x)
        stats=[bool(ok[min(m)]),bool(ok[max(m)]),n-max(m) in ok[max(m)],1 in m,bool(ok.get(1))]
        totals=[i+int(j) for i,j in zip(totals,stats)]
    print("54 distinct rows | min, max, max at x=a, eligible b=1, success b=1:",totals)
    assert totals==[54,53,44,52,52]

def charge(n,V,m):
    low=set(range(1,n+1))-set(V)
    high=set(V)-set(range(1,n+1))
    small={b for b in low if 2*b<=n and 2*b in V}
    used={}
    reserve=[]
    def put(b,y):
        assert y in high and y not in used.values()
        used[b]=y
    for b in sorted(low):
        if b in small: continue
        if 2*b in V:
            put(b,2*b)
        elif b%2:
            put(b,3*b)
        elif 2*b>=n:
            if 2*b==n:
                put(b,3*b+1)
            else:
                sign=1 if (2*b+1)%3 else -1
                put(b,next(y for y in (2*b+sign,3*b+sign) if y in V))
        else:
            reserve.append(b)
    for b in reserve:
        mid=6*((4*b+3)//6)
        pair={mid-1,mid+1}
        assert pair<=high
        put(b,min(pair-set(used.values())))
    assert set(used)==low-small and len(high-set(used.values()))==len(small)-1
    return bool(reserve)

def testF():
    count=[0]*5
    for n in range(3,11):
        for V in combinations(range(1,2*n+1),n-1):
            if V[-1]<=(n-1)*V[0] or gcd(*V)!=1: continue
            if not all(any(y%b==0 for y in V) for b in range(2,n+1)): continue
            m=holes(n,V)
            U=unfilled(n,m)
            hits=list(entries(n,V,m))
            gs=grid(n,V)
            if not gs: assert all(m[b]!=2 for b,j in hits)
            if not hits:
                count[4]+=charge(n,V,m)
            count[0]+=1
            count[1]+=set(m)==set(U) and all(b*h>=n for b,h in m.items())
            count[2]+=not hits
            count[3]+=not (hits or gs)
    print("F census | inputs, restricted, no A, neither, reserve used:",count)
    assert count[:4]==[20915,50,268,0]
    V=(2,9,12,13,14,15,16)
    m=holes(8,V)
    assert all(h*(8-b)<16 for b,h in m.items())
    assert not grid(8,V) and (3,1) in set(entries(8,V,m)) and safe(8,V,25,72)
    print("N=8 weak variant fails, A succeeds at 25/72")
    V=(2,3,5,7,8,10,11,13,18,23,24,25)
    m=holes(13,V)
    assert m=={1:2,4:2,6:3,9:2,12:2} and not list(entries(13,V,m))
    assert charge(13,V,m) and safe(13,V,1,15,True)
    print("N=13 shared 18=3*6=2*9; 23,25 forced; strict 1/15")

def local():
    trials=pairs=0
    for n in range(3,501):
        below=set()
        above=set()
        for b in range(2,2*n//3+1,2):
            if 3*b<=n: continue
            def options(res):
                return {y for y in range(3*(n-b)+1,2*n+1) if (y-res)%b==0}
            if 2*b<n:
                e=n-2*b
                if any(gcd(b,u)==1 for u in range(2*e+1,3*e+1)): continue
                mid=6*((4*b+3)//6)
                for y in [mid-1,mid+1]:
                    assert gcd(y,b)==1 and options(y)=={y} and y>3*n//2
                assert mid not in below
                below.add(mid)
                pairs+=1
            else:
                if 2*b==n:
                    assert options(1)=={3*b+1}
                    choices={3*b+1}
                else:
                    sign=1 if (2*b+1)%3 else -1
                    choices=options(sign)
                    assert choices and choices<={2*b+sign,3*b+sign}
                assert all(gcd(y,6)==1 for y in choices) and not choices & above
                above.update(choices)
            trials+=1
        for mid in below:
            assert len({mid-1,mid+1} & above)<=1
    print("F local even triples N=3..500 | eligible, forced pairs:",trials,pairs)

def logcheck():
    total=0
    for n in range(3,101):
        if n>=4: assert (n+1)**(n//3)<2*(n-1)**(n//3)
        for y in range(n,32*n+1):
            # log mass via product of the right/left ratios of clipped bands.
            a,b=1,1
            for h in range(1,y//n+2):
                lo=max(y,2*(h*n-1))
                hi=min(2*y,2*(h*n+1))
                if hi>lo: a*=hi; b*=lo
            assert a*(n-1)<=b*(n+1)
            total+=1
    print("O1 log mass | N=3..100, N<=y<=32N:",total)

if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    print("O_min odd N=7..105 | 50 lists, front windows:",sum(front(n,lcm(*range(1,2*n+1))) for n in range(7,106,2)))
    check54()
    testF()
    local()
    logcheck()
    print("A00 TEST OK")
