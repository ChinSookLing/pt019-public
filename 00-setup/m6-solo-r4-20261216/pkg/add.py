"""Sufficient induction on the number of runners, same-side endpoint lift."""
from fractions import Fraction as F
from math import gcd
from itertools import combinations_with_replacement

def passes(N,w,x):
    g=gcd(w,x);d=(N-1)*g
    return N*g*((w+d-1)//d)>=w+x

def safe(u,t,N):
    a,D=t.numerator,t.denominator
    return 0<a<D and all(N*min(a*x%D,-a*x%D)>=D for x in u)

def put_back(u,s,w):
    N=len(u)+2
    assert safe(u,s,N-1) and all(passes(N,w,x) for x in u)
    h=int(w*s+F(1,2))
    if N*abs(w*s-h)>=1:return s
    t=F(N*h+(1 if w*s>=h else -1),N*w)
    assert safe((*u,w),t,N)
    assert all(int(x*t)==int(x*s) for x in u)
    return t

def forge(V):
    if not V or any(type(v)!=int or not v for v in V):raise ValueError
    g=gcd(*V)
    u=tuple(sorted(abs(v)//g for v in V))
    N=len(u)+1
    if u[-1]==N and len(set(u))<len(u):
        keep=set(u)
        for a in range(1,N):
            if len(keep)==N-1:break
            keep.add(a)
        u=tuple(sorted(keep))
    if u[-1]<N:t=F(1,N)
    elif N==2:t=F(1,2*u[0])
    else:
        for j in reversed(range(len(u))):
            w=u[j];other=u[:j]+u[j+1:]
            if all(passes(N,w,x) for x in other):
                s=forge(other)
                if s is not None:
                    t=put_back(other,s,w)
                    break
        else:return None
    assert safe(V,t/g,N)
    return t/g

def audit():
    # Direct test of the exact one-runner same-lap condition.
    # For one rightward move the furthest admissible s in a lap is (f+1-1/n)/x.
    good=bad=0
    for N in range(3,17):
        n=N-1
        for w in range(1,51):
            for x in range(1,51):
                fails=False
                for a in range(1,x+1):
                    top=w*(n*a-1)//(n*x)
                    Q=w*a-top*x
                    if N*Q<w+x:
                        s=F(n*a-1,n*x)
                        assert 0<=w*s-top<F(1,N)
                        assert x*F(N*top+1,N*w)>a-F(1,N)
                        fails=True
                        break
                assert passes(N,w,x)==(not fails)
                good+=not fails;bad+=fails
    print('pair conditions',good,bad)
    count=0
    for N in range(2,10):
        for V in combinations_with_replacement(range(1,N+1),N-1):
            t=forge(V)
            assert t is not None and safe(V,t,N)
            count+=1
    print('bounded family with repetitions',count)
    for V in [(1,3,4,5),(1,3,4,5,9),(4,8,13),(1,7,8,9),(-3,9,12,-15),tuple(range(2,51)),(1,2,3,4,2**512+1)]:
        print(V if len(V)<10 and max(V)<100 else 'N='+str(len(V)+1),forge(V))
if __name__=='__main__':audit()
