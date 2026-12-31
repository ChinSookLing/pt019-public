"""PT-019 PAIR. Exact rational and integer checks. Python 3.9+."""
from fractions import Fraction as F
from math import gcd, lcm

def dist(t):
    return min(t % 1, -t % 1)

def bad(n, V, t):
    return [v for v in V if n*dist(v*t)<1]

def score(V, t):
    return min(dist(v*t) for v in V)

def local(V, x, c):
    # Keeping all floor indices fixed, find all shifts satisfying threshold c.
    return (max((c-(v*x)%1)/v for v in V),
            min((1-c-(v*x)%1)/v for v in V))

def component(V, n):
    S=[(F(0),F(1))]
    for v in V:
        T=[(F(n*i+1,n*v),F(n*i+n-1,n*v)) for i in range(v)]
        S=[(max(a,c),min(b,d)) for a,b in S for c,d in T if max(a,c)<=min(b,d)]
    return S

def nine():
    V=list(range(1,9))
    x,y=F(31,36),F(13,36)
    for a,i in [(x,7),(y,3)]:
        assert bad(9,V,a)==[i]
        W=[v for v in V if v!=i]
        assert bad(8,W,a)==[8]
        assert local(W,a,F(1,8))==(-F(1,144),-F(1,576))
    assert (x+y)%1==F(2,9) and score(V,x+y)==F(1,9)
    S=component(V,9)
    assert S==[(F(k,9),F(k,9)) for k in range(1,9) if gcd(k,9)==1]
    X,Y=(component([v for v in V if v!=i],8) for i in (7,3))
    for K,expected in [(X,[(F(9,64),F(7,48)),(F(9,32),F(7,24)),(F(17,40),F(7,16))]),
                       (Y,[(F(17,56),F(5,16)),(F(17,48),F(23,64))])]:
        assert K==expected+[(1-r,1-l) for l,r in reversed(expected)]
    for R in (Y,[(-b,-a) for a,b in Y]):
        sums={t for a,b in X for c,d in R for t,_ in S
              for h in (-1,0,1) if a+c<=t+h<=b+d}
        assert sums=={F(4,9),F(5,9)}
    x,y=F(9,64),F(175,576)
    assert bad(8,V,x)==[7] and bad(8,V,y)==[3] and x+y==F(4,9)
    assert dist(7*y)-dist(7*x)==F(1,9) and dist(3*x)-dist(3*y)==F(1,3)
    assert bad(9,V,x+y)==[] and bad(9,V,x-y)==[6]
    x,y=F(29,36),F(11,36)
    assert score([v for v in V if v!=5],x)==F(6,36)
    assert score([v for v in V if v!=3],y)==F(5,36)
    assert (dist(5*y),dist(3*x))==(F(17,36),F(15,36))
    assert (x+y)%1==F(1,9)
    print("N=9 DOUBLE: 31/36,13/36 -> 2/9; X7 +/- X3 reaches only 4/9,5/9")
    print("N=9 sharp gap: 9/64 + 175/576 = 4/9; changed pair: 29/36 + 11/36 = 1/9 mod 1")

def bounds(I,v):
    a,b=(v*t for t in I)
    return (min(dist(a),dist(b),int(a//1==b//1)),
            max(dist(a),dist(b),F(1,2)*int((a+F(1,2))//1!=(b+F(1,2))//1)))

def six():
    V=(1,5,11,12,13)
    I=(F(1,5),F(14,65))
    J=(F(21,65),F(19,55))
    for Y,i,Z in ((I,5,J),(J,12,I)):
        assert Y in component([v for v in V if v!=i],5)
        a=bounds(Y,i)[1]
        assert a<F(1,6) and bounds(Z,i)[0]-a>=F(1,6)
    assert bounds(J,5)[0]-bounds(I,5)[1]==F(3,11)-F(1,13)
    assert bounds(I,12)[0]-bounds(J,12)[1]==F(2,5)-F(8,55)
    x,y=sum(I)/2,sum(J)/2
    w=(I[1]-I[0]+J[1]-J[0])/2
    t=F(1,6)
    assert bad(6,V,x+y)==[11,13] and bad(6,V,x-y)==[1]
    q={v:(v*x)%1+(v*y)%1-1 for v in (1,11,13)}
    A={v:p for v,p in q.items() if abs(p)<t+w*v}
    assert A=={11:-F(1,26),13:F(1,22)}
    raw=sum(2*t/v for v in A)
    cost=sum(max((t+s*p)/v for v,p in A.items()) for s in (-1,1))
    assert raw==F(8,143)>2*w==F(27,715)>cost==F(5,143)
    ends=(I[0]+J[0],I[1]+J[1])
    assert tuple(score(V,t) for t in ends)==(F(1,5),F(11,65))
    print("N=6: blocked centres 155/286 and -181/1430; cost",raw,"->",cost,"width",2*w)
    print("N=6: safe ends",str(ends[0]),str(ends[1]))

# n: (numerator x,numerator y,deleted i,deleted j) over 3n
SMALL={8:(4,11,6,2),10:(5,16,6,2),12:(4,17,9,2),14:(2,31,1,4),
       16:(4,23,12,2),18:(2,13,1,4),20:(2,25,1,12),22:(2,49,1,4),
       24:(4,11,18,13),26:(2,19,1,4),28:(4,5,21,17),30:(2,19,1,19),32:(2,67,1,10)}

def ap(n):
    d=4*n
    if n%2:
        P=1<<((n//2).bit_length()-1)
        i=n-P
        j=abs(3*i-2*n)
        x=pow(i,-1,d)
        y=(x+2*n)%d
        if n==9: assert (x,y,i,j)==(29,11,5,3)
    elif n in SMALL:
        x,y,i,j=SMALL[n]
        d=3*n
    else:
        k=n
        while k%2==0: k//=2
        u=4 if n%4 else k-8 if k>=9 else k-2 if k>1 else 1
        i=n//2+u
        j=i+4
        assert 2*i>n and 4*j<3*n
        x=pow(i,-1,d)
        y=(-pow(j,-1,d))%d
    def g(h,a): return min(h*a%d,-h*a%d)
    assert i!=j and 1<=i<n and 1<=j<n
    for a,b,h in ((x,y,i),(y,x,j)):
        assert g(h,a)*n<d and g(h,b)*n>=2*d
        assert all((n-1)*g(v,a)>=d for v in range(1,n) if v!=h)
    assert d//gcd(x+y,d)==n
    assert min(n*g(v,x+y) for v in range(1,n))==d

def family(n,k):
    L=lcm(*range(1,2*n+1))
    L*=max(1,(100*n**3+L-1)//L)
    B=[L+2*i for i in range(k)]
    C=[1,n*L]+[k*L+2*k*a+1 for a in range(n-k-3)]
    V=B+C
    assert len(set(V))==len(V)==n-1 and gcd(*C)==1 and max(V)==n*L
    assert all(L%b==0 for b in range(1,2*n+1))
    assert all((n*L*(F(1,b)+F(1,n*L)))%1==0 for b in range(2,n))
    eps=F(1,n*n*(n-1)*L)
    T=[F(1,2*k)+(F(1,3*k*n)+F(j,k))/L for j in range(k)]
    star=T[0]+T[-1]
    for j,x in enumerate(T):
        v=B[(-j)%k]
        assert bad(n,V,x)==[v] and bad(n-1,V,x)==[v]
        assert x+T[k-1-j]==star
        assert dist(v*T[k-1-j])>F(2,n)
    assert score(V,star)>=F(1,n-1)
    W=[v for v in V if v!=L+2]
    for t,c,U in ((star,F(1,n),V),(T[-1],F(1,n-1),W)):
        l,r=local(U,t,c)
        assert l<=-eps and r>=eps
        for s in (-1,1):assert score(U,t+s*eps)>=c
        if t==star and n==3*k+1:
            assert r==eps and (n*L*(t+r))%1==1-c
    if (n,k)==(13,4):
        assert L==26771144400 and star==F(8773736401,35094945600)
        assert score(V,star)==F(1,12) and eps==F(1,54291880843200)
        print("N=13 L=",L,"bad in order:",[bad(n,V,t)[0] for t in T])
        print("N=13 T* =",star,"min =",score(V,star),"right width =",eps)
    return k

if __name__=="__main__":
    nine()
    six()
    for n in range(7,402): ap(n)
    print("AP 7..401:",len(range(7,402)),"inputs")
    cases=[(n,k) for k in range(2,26,2) for n in (3*k+1,3*k+2,4*k,5*k+1,7*k)]
    m=sum(family(n,k) for n,k in cases)
    print("DOUBLE family:",len(cases),"inputs,",m,"front labels")
    print("PAIR CHECKS OK")
