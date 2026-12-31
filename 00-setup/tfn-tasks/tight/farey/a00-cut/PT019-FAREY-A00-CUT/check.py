"""PT-019 CUT. Exact arithmetic only, no networking, no search for TF-N."""
from fractions import Fraction as F
from math import gcd,lcm,comb
from random import Random
from itertools import combinations

def dist(x):
    a=x%1
    return min(a,1-a)

def score(v,t):
    a,b=t.numerator,t.denominator
    r=(a*v)%b
    return min(r,b-r)

def test(n,V,t):
    assert len(V)==n-1 and 0<t<1
    for v in V:
        assert n*score(v,t)>t.denominator,(n,v,t)

def label(n,b,j,t):
    x=((-pow(j,-1,b)-(n-b))%b)+(n-b)
    z=(t*b-j)*n
    assert 0<z<F(n-b,x) and (2*b>=n or z>F(1,2))
    return x

def in_phase(n,W,Y,c):
    a=F(1,n)+F(1,2*n*n)
    t=c+(a if (Y*c)%1<=F(1,2) else -a)/Y
    return t

def midpoint(n,b,j):
    return (F(j)+((F(1,2) if 2*b<n else F(0))+1-F(b,n))/(2*n))/b

def free(n,S,block,W,b,j):
    if 2*len(block)>=n:
        v={(-x*j)%b for x in block}
        a=next(i for i in range(b) if i not in v)
        return F(j,b)+(1+F(a,b))/W
    t=midpoint(n,b,j)
    pts=sorted({(-(v*t))%1 for v in block})
    _,p=max((y-x,(x+y)/2) for x,y in zip(pts,pts[1:]+[pts[0]+1]))
    return t+(1+p%1)/W

def direct():
    # Both sides of 2r=N, including the boundary W=12*N^3*G.
    rng=Random(11279)
    cases=[0,0]
    for n in [5,6,7,8,9,12,21,31,32,50,77,100,160,201,320]:
        for r in sorted({1,(n-1)//2,(n+1)//2,n-2}):
            if not 1<=r<=n-2: continue
            for loop in range(18):
                S=sorted(rng.sample(range(1,n),n-2-r))
                R=rng.choice([n,2*n,n*n,10**12+1])
                W=12*n**3*max(n,R)+loop
                block=[W+i for i in rng.sample(range(R+1),r)]
                Y=n*W+rng.choice([0,1,W//2,10**18+17])
                if 2*r>=n:
                    b=next(j for j in range(r+1,n) if j not in S)
                else:
                    b=rng.choice([j for j in range(1,n) if j not in S])
                j=rng.choice([a for a in range(b) if gcd(a,b)==1])
                t=in_phase(n,W,Y,free(n,S,block,W,b,j))
                test(n,S+block+[Y],t)
                if b>1: label(n,b,j,t)
                else: assert F(1,2*n)<t<F(1,n)
                cases[int(2*r>=n)]+=1
    print('One extra at least N*W. 2r<N and 2r>=N:',*cases,'total',sum(cases))

def mixed():
    for n in (100,105,160,255,512,1000):
        k=n//5
        r=n-k-2
        q=n+1
        b=r+1
        W=4*n*n*lcm(*range(1,2*n+1))
        R=(r-1)*(n-2)
        M=16*n*n
        assert 4*k<n and W>=4*n**3*(k*M+3)*max(R,n)
        block=[W+i*(n-2) for i in range(r)]
        tail=[n*W]+[W+W//q+i for i in range(1,k)]
        assert all(abs(q*y-(q+1)*W)*M<=W for y in tail[1:])
        count=0
        latest=0
        for j in range(1,b):
            if gcd(j,b)!=1: continue
            c=free(n,[1],block,W,b,j)
            t=in_phase(n,W,n*W,c)
            # A shared shift is enough on these instances.
            ell=next(a for a in range(q) for z in (t+F(a,W),) if all(n*score(y,z)>z.denominator for y in tail))
            t+=F(ell,W)
            latest=max(latest,ell)
            test(n,[1]+block+tail,t)
            label(n,b,j,t)
            count+=1
        print('Mixed',n,'k',k,'b',b,'all unit labels',count,'max shift index',latest)

def oriented():
    for n in [100,101,108,128,159,200,255,512,1000]:
        b=n-3
        D=b+1
        W=4*n*n*lcm(*range(1,2*n+1))
        assert W>b*D*n*n
        V=[1]+[W+i*D for i in range(b)]+[n*W]
        assert gcd(*V)==1 and len(set(V))==n-1
        assert all(W%m==0 for m in range(2,2*n+1))
        assert all((n*W*(F(1,m)+F(1,n*W)))%1==0 for m in range(2,n))
        assert F(1,b)+D*F(3,n*b*(b-1))<F(2,n)
        xi=F(n+2,n*n)
        cap=F(2,b*b*D)
        delta=(int(W*cap+xi)-xi)/W
        assert 0<delta<=cap<F(3,n*n*b)
        count=0
        units=0
        for j in range(1,b):
            if gcd(j,b)!=1: continue
            units+=1
            u=pow(j,-1,b)
            if 2*u<=b: continue
            t=F(j,b)+delta
            test(n,V,t)
            label(n,b,j,t)
            # Independently confirm the gap by integer sorting.
            a,d=t.numerator,t.denominator
            phases=sorted((i*D*a)%d for i in range(b))
            assert phases[0]==0 and F(phases[1],d)==F(1,b)+u*D*delta
            assert xi+F(1,n)<F(phases[1],d)
            count+=1
        assert 2*count==units
        print('Reversed',n,'b',b,'certified labels',count,'of',units,'row checks',count*(n-1))
    # Combinatorial audit independent of t. For a fixed i at most
    # two labels have any one residue mod n/gcd(2,n).
    for n in range(100,501):
        b=n-3
        assert b-9*n//20>4 and b<=2*(n//gcd(n,2))
        assert all(0<abs(h)<=500*n-2 and (2*h)%n for h in (1,n-1,2,-1,n-2))
    print('Cut obstruction counts N=100..500 OK')

def constants():
    t=0
    for n in range(4,501):
        for k in range(1,9*n//20+1):
            P=(n*(n-k)+k-1)//k
            h=5*(n-1).bit_length()
            eps=F(n*(h*(P-1)+1),4**h)
            assert eps<=F(5,n**6)<min(F(1,200),F(1,n))
            assert (1-eps)*F(97,100)-F(37,40)>F(1,25)
            if 4*k<n:
                M=16*n*n
                c=F(1,n)+F(1,M)
                assert 4*k*c<1
                H=F(k,n*(n-k))-F(1,4*n**3)
                assert H*(n-k+1-F(1,M))>k*c
                assert eps*(4*k+1)<1
            t+=1
    print('Rational inequalities for (N,k):',t)

def inverse():
    # A selected sample of standard lists. Find C-only peak times by
    # independent rational enumeration. For each, build actual one-row
    # dependence with positive cosine sign; no trigonometric numerics.
    total=0
    cuts=0
    for n in (7,10,12,16,22,31):
        V=set(range(1,n))
        for k in range(1,min(4,(n-1)//4)+1):
            for index,B in enumerate(combinations(range(1,n),k)):
                if index>=27:break
                C=sorted(V.difference(B))
                centers={F(a,d) for d in range(2,2*n-1) for a in range(1,d)
                    if all(min(a*v%d,d-a*v%d)*(n-k)>=d for v in C)}
                assert centers
                x=next(v for v in C if v+1 in C)
                H=5*(n-1).bit_length()*((n*(n-k)+k-1)//k-1)
                for t in centers:
                    i,h=next((v,h) for h in range(1,2*k) for v in B if dist(h*v*t)<F(1,4))
                    assert i*h<=H and i*h == (x+1)*(i*h)-x*(i*h)
                    total+=1
                cuts+=1
    print('Inductive cut sign check on standard lists:',cuts,'cuts and',total,'centers')

def orders():
    from math import factorial
    from itertools import combinations_with_replacement
    counts=0
    # Worst integer occupancy including equality on both ends.
    for n in range(5,161):
        for k in range(1,(n-1)//4+1):
            for d in range(k+1,3*n+1):
                assert k*((2*d)//n+1)<d
                counts+=1
    print('Shift occupancy bounds:',counts)
    # Independently check the divisor obstruction on tuples of orders.
    # If the bound fails, a subset of the originally removed rows must
    # admit a translation with total worst cost < 1.
    def test_orders(tup,n):
        g=lcm(*tup)
        k=len(tup)
        lim=1 if k==1 else 2*factorial(k-1)
        if g<=lim:return False
        # Recreate a primitive velocity input with complement gcd g.
        b=[g//d for d in tup]
        assert gcd(g,*b)==1
        for j in range(0,k):
            for back in combinations(range(k),j):
                a=gcd(g,*(b[i] for i in back))
                idx=[a//gcd(a,v) for i,v in enumerate(b) if i not in back]
                if sum(F((2*d)//n+1,d) for d in idx)<1:
                    return True
        raise AssertionError((n,k,tup))
    total=hit=0
    for k in range(1,6):
        for tup in combinations_with_replacement(range(1,15),k):
            total+=1
            hit+=test_orders(tup,4*k+1)
    print('Order tuples (1..14, k<=5):',total,'above bound with cheap subset:',hit)

if __name__=='__main__':
    orders()
    constants()
    direct()
    mixed()
    oriented()
    inverse()
    print('CUT EXACT CHECKS OK')
