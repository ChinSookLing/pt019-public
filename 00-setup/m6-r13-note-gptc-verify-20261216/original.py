from fractions import Fraction as F
from math import gcd, lcm
from collections import Counter

def folds(V, t):
    a, D = t.numerator, t.denominator
    return [min((a*v)%D, (-a*v)%D) for v in V]

def safe(V, t):
    return 0 < t < 1 and (len(V)+1)*min(folds(V,t)) >= t.denominator

def read(V, h):
    *X,x,y,W = V
    N = len(V)+1
    assert 5 <= h <= N-3 and h != 6
    assert V[0] > 0 and all(a<b for a,b in zip(V,V[1:]))
    assert 2*W > h*y and W <= N*x and W*(y-x) <= x*y
    assert all(u%h and any(A%(N*u)==0 for A in (x,y,W)) for u in X)
    if x%h and y%h:
        return (F(1,h),'grid') if W%h else (F(1,h)+F(1,N*W),'W')
    r = 1
    if any(v%h in (1,h-1) for v in (x,y)):
        r = 2 if h%2 else h//2-(1 if h%4==0 else 2)
    assert gcd(r,h)==1 and all((r*v)%h not in (1,h-1) for v in (x,y))
    sign = 1 if 2*((W*r)%(N*h)) <= N*h else -1
    t = F(r,h) + F(sign,N*x)
    step = N*folds([W], t)[0] < t.denominator
    if step:
        t += F(2*sign,N*W)
    return t, ('+' if sign>0 else '-') + str(int(step))

if __name__ == '__main__':
    X=(10,12,15,20,30,60)
    for Y in [(67,74,600),(70,71,600)]:
        V=X+Y
        t,b=read(V,7)
        assert safe(V,t)
        print(Y,t,b,folds(V,t))
    print('reverse',folds(X+(70,71,600),F(199,700)))
    counts=Counter()
    for N in range(9,20):
        for h in range(5,N-2):
            if h==6: continue
            for M in (60,120,180,240,360,420,630):
                W=N*M
                for x in range(M+1,M+15):
                    for y in range(x+1,x+9):
                        if 2*W<=h*y or W*(y-x)>x*y: continue
                        U=[u for u in range(1,M+1) if u%h and
                           any(A%(N*u)==0 for A in (x,y,W))]
                        if len(U)<N-4: continue
                        for X in sorted({tuple(U[:N-4]),tuple(U[-(N-4):])}):
                            V=X+(x,y,W)
                            t,b=read(V,h)
                            assert safe(V,t), (V,h,t,b)
                            counts[b]+=1
                            counts['equality']+=N*min(folds(V,t))==t.denominator
    print('tested',sum(v for b,v in counts.items() if b!='equality'))
    print(sorted(counts.items()))

def example(h):
    N=h+3
    M=lcm(*(d for d in range(2,N+1) if d!=h))
    x=h*((7*M+6*h-1)//(6*h))
    return tuple(range(1,h-1))+(M,x,x+1,N*M)
assert safe((5,7,10,14,35,70,84,85,700), F(1,9))
for h in range(7,201):
    if not all(h%d for d in range(2,h)): continue
    V=example(h)
    N=h+3
    M,x,y,W=V[-4:]
    p,q=F(W,y),F(W,x)
    assert 3*N-2 < 2*(p+q) < 4*(N-1)
    assert all(M%d==0 or x%d==0 for d in range(2,N+1))
    t,branch=read(V,h)
    assert safe(V,t)
    if h==7:
        print('V',V,t,folds(V,t))
        back=F(2,7)+F(1,4200)
        assert t==F(1199,4200) and not safe(V,back)
        print('other',back,folds(V,back))
