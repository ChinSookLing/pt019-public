"""Offline PT-019. Explicit integer/rational checks, Python 3.9+."""
from fractions import Fraction as F
from math import gcd, lcm, prod
from random import Random
from bisect import bisect_right

def good(n, y, t):
    a, d = t.numerator, t.denominator
    return n*min(a*y%d,-a*y%d)>d

def spread(n, V):
    Q=sorted(y for y in V if y>2*n)
    return max((bisect_right(Q,128*n*n*y)-i for i,y in enumerate(Q)),default=0)

def constants():
    assert F(24,25)**100>F(1,64)
    assert F(50,29)+F(23,116)<2
    assert prod(1+(F(p,p-1)**4-1)/p for p in (2,3,5,7,11,13))<32
    assert (1+F(1,16))**4-1<F(5,16) and 32*F(16,11)<48
    assert 48*F(6,95)**4<F(1,1000)
    assert sum(F(1,p*p) for p in (2,3,5,7,11,13,17,19))+F(1,19)<F(1,2)
    assert F(1,2)-F(84,100)+F(4,100)+F(1,1000)+F(1,3)+F(3,1000)<F(43,1000)
    assert F(99,2000)>F(108,95)*F(43,1000)
    u=F(3*999-2*1001,3*999+2*1001)
    assert u==F(995,4999)
    assert 2*(u+u**3/3)>(F(1,6)+F(22,1000))*F(2000,999)+F(1,40)
    print("rational constants OK")

def arithmetic():
    pairs=0
    for s in range(1,501):
        for e in range(s+1):
            u=F(e,s)
            assert F(29)/(29+21*u)*(3+2*u)/5>=F(29,50)
            pairs+=1
    instances=0
    for n in range(3,101):
        table={}
        for b in range((n+1)//2,n):
            for m in range(2,(3*n-1)//(n-b)+1):
                y=m*b
                assert n<=y<3*n*n
                assert y//n+1<=m<=y//n+3
                if m*(n-b)>=n:
                    assert (y+n-1)//n+1<=m<=(y+n-1)//n+2
                table.setdefault(y,[]).append((b,m))
                instances+=1
        for y,items in table.items():
            assert len(items)<=3 and sum(m*(n-b)>=n for b,m in items)<=2
            core=[(b,m) for b,m in items if 2*b>n and y<=2*n
                  and not (m==2 and (4*b<3*n or (2*b)%3==0))]
            if core:
                assert len(core)==1 and 2*y>=3*n
    # Demonstrate that two owners are actually possible.
    assert [(b,120//b) for b in range(23,46) if 120%b==0 and
            46<=(120//b)*(46-b)<138]==[(24,5),(30,4)]
    actual=(set(range(1,46))-{24,30})|{120,lcm(*range(1,93))}
    assert len(actual)==45 and all(min(x for x in actual if x%b==0)==120 for b in [24,30])
    print("lookback (s,e)",pairs,"| multiplier triples",instances,"| N=46 y=120 two owners")

def subtract(n,parts,v):
    out=[]
    for l,h in parts:
        first=int(l*v)
        last=int(h*v)+1
        for k in range(first,last+1):
            a,b=F(k*n-1,n*v),F(k*n+1,n*v)
            if a>=h: break
            if b<=l: continue
            if l<a: out.append((l,a))
            l=max(l,b)
            if l>=h: break
        if l<h: out.append((l,h))
    return out

def bands():
    rng=Random(289)
    tests=0
    peak=0
    for n in (100,101,227,1001):
        for _ in range(24):
            d=rng.randint(20,100)
            l=F(rng.randrange(d),d); L=F(1,d)
            pieces=[(l,l+L)]
            # Explicit interval arithmetic for a short prefix.
            init=sorted(rng.sample(range(1,20*d+1),rng.randint(3,13)))
            for y in init: pieces=subtract(n,pieces,y)
            for y in (20*d+1,20*d+2,rng.randrange(21*d,27*d)):
                old=sum((b-a for a,b in pieces),F(0))
                prev=len(pieces)
                peak=max(peak,prev)
                pieces=subtract(n,pieces,y)
                width=sum((b-a for a,b in pieces),F(0))
                assert n*(old-width)<=2*old+F(2*prev,y)
                assert n*(old-width)<=2*L+F(2,y)
                tests+=1
    print("exact short interval cuts",tests,"| largest previous component count",peak)

def schedule():
    # Abstract worst-loss recurrence. Fast rows are NOT explicitly expanded.
    rng=Random(1904)
    late=front=0
    for n in (100,128,501,1001):
        R=128*n*n
        for s in (1,n//100,n//10):
            s=max(1,s)
            A=2*n
            for mode in (0,1):
                ys=[]
                y=A
                for i in range(n-1):
                    if mode==0:
                        y=max(y+1,ys[i-s]*R+1 if i>=s else A+1)
                    else:
                        y=max(y+rng.randrange(1,101),ys[i-s]*R+1 if i>=s else 2*A)
                    ys.append(y)
                U=[F(5*s,n)]
                for i,y in enumerate(ys):
                    if y<=R*A:
                        v=U[-1]-F(21,10*n)
                        front+=1
                    else:
                        j=bisect_right(ys,y//R,0,i)
                        assert i-j<s
                        assert 50*U[-1]>=29*U[j]
                        v=U[-1]-F(2,n)*(U[j]+F(23,2560*n))
                        assert v>=F(n-4,n)*U[-1]
                        late+=1
                    U.append(v)
                assert U[-1]>=F(29*s,640*n)
    print("abstract recurrence | first",front,"late",late)

def construct(n,q,width,pure):
    assert n%4==1 and n>=1001
    T=lcm(*range(1,2*n+1))
    assert T>n**4
    R=128*n*n
    tail=[T,n*T]
    last=n
    while len(tail)<q:
        first=1+R*(last+1)
        for j in range(min(width,q-len(tail))):
            last=first+j*n*n
            tail.append(last*T+1)
    if pure:
        upper=(n+1)//2+1+q
        low=set(range(upper+1,n))|set(range(n,2*n,2))|{2*n}
    else:
        low=set(range(1,n-q-1))|{2*n-2}
    V=sorted(low|set(tail))
    assert len(V)==n-1 and len(tail)==q and gcd(*tail)==1 and gcd(*V)==1
    assert V[-1]>(n-1)*V[0] and spread(n,V)==width
    assert len([y for y in V if y>2*n])==q and all(T%r==0 for r in range(1,2*n+1))
    D=set(range(1,n))-low
    U=set()
    assert n>=1000 and 100*width<=n and (100*q >= (49 if pure else 84)*n)
    for b in D:
        y=next((v for v in range(b,2*n+1,b) if v in low),T)
        assert y%b==0 and T%y==0
        if (y//b)*(n-b)>=n:
            U.add(b)
            # For all numerators nT*(j/b + 1/(ny)) is integral.
            assert n*T%b==0 and n*T%(n*y)==0
    assert (U==D)==pure
    if not pure: assert D-U=={n-1}
    b=(n+3)//2
    assert b in U and all(y%b for y in low)
    t=F(1,b)+F(n+2,n*n*T)
    z=n*(b*t-1)
    assert F(b,T)<z<F(n-b,b-1) and all(good(n,y,t) for y in V)
    labels=0
    if pure:
        for v in range(1,(n+1)//2):
            assert v in D
            a=n-v
            for x in range(a,n):
                if gcd(v,x)>1: continue
                ys=range(x+v,2*n,v)
                seq=[y for y in ys if y%2]
                assert all(y in low for y in seq)
                assert a*x<seq[0]*a<(n+v)*x
                assert 2*a<seq[-1]<2*(n+v)
                assert all((n+v)*y>a*w for y,w in zip(seq,seq[1:]))
                labels+=1
    print("large", "pure" if pure else "mixed","N",n,"q",q,"s",width,
          "max bits",V[-1].bit_length(),"| blocked front windows checked",labels,
          "| strict b",b,"all",len(V),"rows verified")

if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    constants()
    arithmetic()
    bands()
    schedule()
    for n in (1001,2001):
        construct(n,(49*n+99)//100,n//100,True)
        construct(n,(84*n+99)//100,n//100,False)
    print("A00 TEST OK")
