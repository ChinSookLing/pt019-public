"""PT-019 JUMP. Python 3.9+. Exact named checks, no population search."""
from fractions import Fraction as F
from math import isqrt, prod, lcm, gcd

def fold(v, t):
    r = v*t.numerator % t.denominator
    return F(min(r,t.denominator-r),t.denominator)

def at(V,t):
    return min(fold(v,t) for v in V)

def peak(V):
    # All positive local maxima have opposite active slopes, or height 1/2.
    return max((at(V,F(k,q)),F(k,q)) for q in {u+v for u in V for v in V}
               for k in range(1,q))

def ledger(N,V):
    A = set(range(1,N//2+1))-V
    D = set(range(N//2+1,N))-V
    H = {v for v in V if v>N}
    nbr = {v:{b for b in D if v%b==0} for v in H}
    U = {v for v in H if not nbr[v]}
    doubles = {v//3 for v in H if len(nbr[v])==2}
    assert all(len(nbr[v])<=2 for v in H)
    assert len(H)+int(N in V)<=len(A)+len(D)
    assert all(s%2==0 and 2*s>N and 3*s<2*N and 3*s//2 in D for s in doubles)
    seen = set()
    for s in sorted(doubles):
        for e in (-1,1):
            q = 3*s+e
            if q-s==N and N in V:
                continue
            assert q%2==1 and 3*N<2*q<4*N and N<=q-s and 2*(q-s)<3*N
            assert not (seen & {q,q-s})
            seen.update({q,q-s})
            assert V & {q,q-s} <= U
            assert {v for v in V if N*min((v*3)%q,(-v*3)%q)<=q}==V & {q,q-s}
    return (len(A),len(D),len(H),len(doubles),len(U))

def constants():
    primes=[p for p in range(5,101) if all(p%i for i in range(2,isqrt(p)+1))]
    R=prod(1+(F(p,p-1)**12-1)/p for p in primes)
    assert R<12 and 12*F(101,100)**11<14 and 12*F(100,86)<16
    assert 39*8**2<=4096 and 39*16**2<=2*5*7*11*13
    assert 8*4096 < F(5,2)**12 and 8192<F(9,4)**12
    assert F(4096,240)>2 and (F(4096,240)-2)**2>F(4096,39)
    assert F(1,216)>F(1,512) and (F(1,216)-F(1,512))**2>F(1,4096*39)
    assert 1024*(F(1,140)-F(1,512))>4
    assert F(385,1)/(12*F(77,48))-8>6 and F(1024,77)-4>6
    print('12th moment: primes =',primes)
    print('product < 12, exact floor(1000*product) =',int(1000*R))
    print('tail, small N, large N constants: OK')

def local_windows():
    N=12
    b,d=17,19
    q=b+d
    V=(set(range(1,N))-{2})|{15}
    t=F(pow(b,-1,q),q)
    assert q==3*N and t==F(17,36) and at(V,t)==fold(15,t)==F(1,N)
    print('boundary q=3N:',t,at(V,t))
    b,d=13,16
    q=b+d
    k=pow(b,-1,q)
    a=(k*b-1)//q
    c=(k*d+1)//q
    assert b*c-a*d==1
    left=(a+F(b-N,N*(2*b-d)))/b
    right=(a+F(2*N-b,N*(2*d-b)))/b
    assert left<F(k,q)<right
    def semigroup(v):
        return any((v-i*b)%d==0 for i in range(v//b+1))
    for v in range(1,2*N+1):
        if v != d-b and not semigroup(v):
            assert (v*left)//1==(v*right)//1
            assert min(fold(v,left),fold(v,right))>=F(1,N)
    assert max(abs(q*t-k) for t in [left,right])<F(1,N)
    print('Farey window:',left,F(k,q),right,'covered by row',q)

def named():
    for N,V in [(12,set(range(1,12))), (8,{1,2,3,4,5,7,12}),
                (12,set(range(1,12))-{10}|{20}),
                (12,set(range(1,12))-{11}|{22}),
                (12,{1,2,3,4,5,6,14,18,20,22,24})]:
        P,t=peak(V)
        assert at(V,t)==P and P>=F(1,N)
        if P==F(1,N):
            assert N not in V and 2*N not in V and ledger(N,V)[-2:]==(0,0)
            assert at(V,F(1,N))==P
        print('named',N,sorted(V),'(a,D,H,F,W)',ledger(N,V),'M',P,'at',t)
    for N in (12,14,1024,2048,4096):
        m=N//2
        s=m+2-m%2
        a=N//1024
        V=(set(range(1,m+1))|set(range(N+2,2*N+1,2)))-{2*s}
        V-={m-i for i in range(1,a+1)}
        V|={2*N-(2*i-1) for i in range(1,a+1)}
        assert len(V)==N-1 and max(V)==2*N and ledger(N,V)[0]==a
        assert all(any(v%d==0 for v in V) for d in range(2,N+1))
        assert {1,2,3,4,5,6}<=V
        t=F(3,3*s-1)
        assert at(V,t)>F(1,N)
        print('family',N,'(a,D,H,F,W)',ledger(N,V),'t',t,'min',at(V,t))
    print('named checks: OK')

def filters():
    N=4096
    m=N//2
    H=set(range(N+2,2*N+1,2))
    for s,d,role in [(2048,6145,"even"),(1,5635,"middle"),(2047,6155,"tail")]:
        V=(set(range(1,m+1))-{s}) | H
        assert len(V)==N-1 and gcd(d,s)==1
        if role=="even":
            b=d-s
            assert b%2 and b%3 and d%3 and N<b<d and b+d<3*N
            q=b+d
            t=F(pow(b,-1,q),q)
        else:
            assert d%2
            if role=="middle":
                assert 4*N+s<3*d and 2*d+s<3*N and (d+s)%3
                assert d-s in H and d+s in H
            else:
                assert 2*N-s<d<2*N and (d+s)%4==2 and d%3 and (d-s)%3
                assert d-s in H
            u,w=(d-s)//2,(d+s)//2
            assert not ({d,u,w}&V) and d+u>2*N and d+w>2*N
            t=F(pow(u,-1,d),d)
        assert at(V,t)>F(1,N)
        print(role,"hole",s,"t",t,"min",at(V,t))
    V=(set(range(1,m+1))-{1})|H
    y=10**9+7
    Z=(V-{2*N})|{y}
    D0=sum(y%b==0 for b in range(m+1,N) if b not in Z)
    L0=sum(any(z%q==0 for z in (3*y,3*y-1,3*y+1)) for q in range(3*N//2+1,2*N))
    J=sum(any(z%q==0 for z in (y,y-1,y+1,2*y-1,2*y+1)) for q in range(N+1,3*N))
    delta=2*D0+L0+2*J
    assert 2+delta<2+F(N,96)-1
    t=F(pow(2817,-1,5635),5635)
    assert at(Z,t)>F(1,N)
    print("outlier",y,"D0 L0 J delta",D0,L0,J,delta,"t",t,"min",at(Z,t))
    N=1024
    L=lcm(*range(1,3*N+1))
    m=N//2
    s=m+2
    V=((set(range(1,m+1))|set(range(N+2,2*N+1,2)))-{2*s,m-1})|{2*N-1}
    Z={v if v<=6 else v+L for v in V}
    t=F(3,3*s-1)
    assert at(V,t)==at(Z,t)>F(1,N)
    assert all(L%q==0 for q in range(1,3*N+1))
    print("shifted",N,"L bits",L.bit_length(),"t",t,"min",at(Z,t))

if __name__=='__main__':
    constants()
    local_windows()
    named()
    filters()
