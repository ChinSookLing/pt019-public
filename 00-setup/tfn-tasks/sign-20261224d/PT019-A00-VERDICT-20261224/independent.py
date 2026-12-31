"""Independent arithmetic checks. Python 3.9+, no third-party dependencies."""
from fractions import Fraction as F
from math import gcd, lcm
from bisect import bisect_left
from itertools import accumulate

def odd_case():
    # FRONT-BACK (10). Never round a segment or a sum.
    # u in [2a, 3a), gcd(u,2b)=1. Split at u=20a/9.
    # The first part costs 7/60 each, the second a/u-1/3.
    B=1848
    phi=list(range(B))
    w=[0]*B
    for p in range(2,B):
        if phi[p]==p:
            for b in range(p,B,p):
                w[b]+=1
                phi[b]-=phi[b]//p
    nb=na=0
    worst=(F(1),-1,-1)
    for b in range(3,B,2):
        if phi[b]>=48*2**w[b]:
            continue
        nb+=1
        units=[u for u in range(1,3*b+1,2) if gcd(u,b)==1]
        assert bisect_left(units,2*b)==phi[b]
        # Integer prefix sums on a common denominator for each b.
        D=lcm(60,*units)
        pref=[0]+list(accumulate(D//u for u in units))
        for a in range((b+1)//2,b+1):
            na+=1
            i=bisect_left(units,2*a)
            j=bisect_left(units,(20*a+8)//9)
            k=bisect_left(units,3*a)
            num=(j-i)*7*(D//60)+a*(pref[k]-pref[j])-(k-j)*(D//3)
            den=D*phi[b]
            assert 640*num>9*den
            if num*worst[0].denominator < den*worst[0].numerator:
                worst=(F(num,den),b,a)
    assert (nb,na)==(121,13129)
    ratio,b,a=worst
    assert (b,a)==(15,10)
    direct=sum(min(F(7,60),F(a,u)-F(1,3)) for u in range(2*a,3*a)
               if gcd(u,2*b)==1)/phi[b]
    assert direct==ratio
    print("FRONT-BACK (10):",nb,"moduli,",na,"pairs. Exact minimum",ratio,
          "at (b,a) =", (b,a), "excess over 9/640 =",ratio-F(9,640))

def readback():
    one=[*range(1,30),31,120]
    two=[*range(1,28),29,31,120,2442564914441652000]
    for v,expected in [(one,[55,72]),(two,[50,55,59,68,72,77])]:
        assert len(v)==31
        good=[k for k in range(1,127) if 32*min(min(k*x%127,-k*x%127) for x in v)>=127]
        assert good==expected
        print("Sign127: closed =",good,"least numerator slack =",32*min(
            min(good[0]*x%127,-good[0]*x%127) for x in v)-127)
    assert (1+F(5,5*7))/2==F(4,7)
    assert 7*(7-1)>=7
    for n in (1001,2001):
        b=(n+3)//2
        tbase=4*n**4*b
        t=F(1,b)+F(n+2,n*n*tbase)
        assert (n*tbase*t)%1==F(2,n)
    print("FO b=2 x=5 upper = 4/7. SCALES phase = 2/N.")

def constants():
    for K,alpha,beta in [(1000,F(1,6),F(1,50)),(4000,F(1,5),F(1,960))]:
        u=F(2*K-7,10*K+1)
        assert F(16128,K**2)<=beta
        assert 2*(u+u**3/3)>(alpha+beta+F(2,K))*F(2*K,K-1)
    assert F(19,72)>F(1,4)+F(1,10000)+F(170,15000)
    assert F(5,2)*F(17,12)*F(89,80)*F(30,19)<7
    assert F(35,16)*F(11,10)*48*16==1848
    assert F(1,60)-F(7,60*48)>F(9,640)
    assert F(24,25)**100>F(1,64)
    assert F(391,400)**100>F(1,10)
    assert F(99,2000)>F(108,95)*F(43,1000)
    u=F(995,4999)
    assert 2*(u+u**3/3)>(F(1,6)+F(22,1000))*F(2000,999)+F(1,40)
    assert 48*F(6,95)**4<F(1,1000)
    assert F(3,20)*F(3,125)-F(7,4000)-F(3,4000)==F(11,10000)
    assert F(11,10000)*F(2,99)==F(1,45000)
    print("Exact constant checks OK.")

def example(m):
    assert m%2==0 and m>=32
    n=3*m+4
    b=2
    H=500*n-2
    L=F(1,40*n)
    A=2*32*40*n-2
    U=4*n*(H+A)
    d=lambda i:4*n*i*i
    W=4*n*lcm(*range(1,2*n+1))
    assert W>H*(U+d(m-1)+n)+A and U>H*n+A
    fast=[W+i for i in range(2*m+1)]+[W+U+d(i) for i in range(m)]+[n*W]
    v=[1]+fast
    assert len(set(v))==len(v)==n-1 and max(v)==n*W
    assert all(W%a==0 for a in range(1,2*n+1))
    # All missing denominators 2..N-1 have first multiple W.
    assert W*(n-(n-1))>=n*(n-1)
    assert F(2*m,n)<F(4,5)
    assert F(6,n)+F(11,20)<F(17,20)
    assert (2*m+1)-(2*n)//5>=4
    assert F(4,n)*(m-n//100)>F(17,20)
    assert L*min(fast)>80 and max(fast)<128*n*n*min(fast)
    assert all(U+d(i)>2*n for i in range(m))
    t=F(1,2)+F(1,4*n)+F(n-1,4*n*W)
    assert F(1,2)<(2*t-1)*n<F(11,20)
    assert min(min((x*t)%1,(-x*t)%1) for x in v)>F(1,n)
    print("JOIN + LOCK example N =",n,"raw cluster",2*m+1,"separate rows",m,
          "coefficient and direct witness checks OK.")

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    odd_case()
    readback()
    constants()
    for m in (32,34,64,100,332):
        example(m)


def two_clusters(n):
    assert n>=100 and n%2==0
    H=500*n-2
    A=2560*n-2
    W=4*n*lcm(*range(1,2*n+1))
    U=4*n*(H+A)
    first=list(range(W,W+n-3,2))
    second=list(range(W+U+1,W+U+n-4,2))
    v=[1]+first+second+[n*W]
    assert len(set(v))==len(v)==n-1
    assert W>2*H*(U+1+n)+A and 2*(U+1)>2*H*n+A
    assert min(second)-max(first)>2*n
    assert len(first)-(2*n)//5>=4
    assert all(W%x==0 for x in range(1,2*n+1))
    assert (n-1)*n<=W
    assert F(11,10)+F(10,n)>F(17,20)
    assert F(11,10*n)*(n-3-n//100)>F(17,20)
    assert (1-F(11,20)-F(4,n))*(1-F(11,20)-F(6,n))>F(3,20)
    t=F(1,2)+F(1,4*n)+F(n-1,4*n*W)
    assert F(1,2)<(2*t-1)*n<F(11,20)
    assert min(min((x*t)%1,(-x*t)%1) for x in v)>F(1,n)
    print("Double cluster N =",n,"rows",len(first),len(second),
          "charge",F(11,10)+F(10,n),"direct witness OK.")

if __name__=="__main__":
    for n in (100,102,196,400,1000):
        two_clusters(n)


def widened_example():
    n=160
    W=4*n*lcm(*range(1,2*n+1))
    v=[1]+list(range(W,W+n-3))+[n*W]
    assert len(v)==n-1
    labels=0
    for b in range(25,32):
        # First k divisible by b such that k+1/4 > W/(2N).
        k=b*(int((F(W,2*n)-F(1,4))//b)+1)
        z=F(n,W)*(k+F(1,4))
        assert F(1,2)<z<F(11,20)
        for x in range(n-b,n):
            if gcd(x,b)!=1:
                continue
            j=(-pow(x,-1,b))%b
            t=(j+z/n)/b
            assert min(min((t*y)%1,(-t*y)%1) for y in v)>F(1,n)
            labels+=1
    print("Wider JOIN window N = 160, b = 25..31. All",labels,"labels strictly safe.")
if __name__=="__main__":
    widened_example()

