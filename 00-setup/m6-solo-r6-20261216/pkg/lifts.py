"""Constructions of rational safe times. No dependence on a speed scan."""
from fractions import Fraction as F
from math import gcd
def dist(x):
    return min(x%1,(-x)%1)
def safe(V,t,N):
    a,d=t.numerator,t.denominator
    return all(N*min(x*a%d,-x*a%d)>=d for x in V)
def split(V,p):
    assert p>=2 and V and all(type(x)==int and x!=0 for x in V)
    X=tuple(sorted({abs(v)//p for v in V if v%p==0}))
    Y=tuple(abs(v) for v in V if v%p!=0)
    if not all(gcd(y,p)==1 for y in Y):raise ValueError('nonunit exception')
    return X,Y
def shifts(s,p,K):
    for i in range(K):
        for h in range(int(i>0),p):
            yield i,h,((p**i*s+h)/p)%1
def ladder(V,p,K,s):
    assert type(s)==F and K>=1
    N=len(V)+1
    X,Y=split(V,p)
    if N<p*(p**(K-1)+1) or len(Y)>K*(p-1):return None
    if not all(safe(X,s*p**i,N) for i in range(K)):return None
    for i,h,t in shifts(s,p,K):
        if safe(V,t,N):
            assert 0<t<1
            return t
    raise ArithmeticError('ladder contradiction')
def odd_relation(V,terms):
    X,Y=split(V,2)
    N=len(V)+1
    if len(Y)!=2 or len(terms)%2==0 or 2*len(terms)>N:return None
    if sum(terms)%1 or not all(safe(X,s,N) for s in terms):return None
    for s in terms:
        for h in (0,1):
            t=((s+h)/2)%1
            if safe(V,t,N):
                assert 0<t<1
                return t
    raise ArithmeticError('odd relation contradiction')
def pin(p,K,N,i,h):
    # One velocity vetoing a prescribed position for s=1/(N-1), D=-1 mod p.
    D=N-1
    assert N%p==0 and N>=p*(p**(K-1)+1)
    if i==0 and h==1:return D
    u=pow(p**i,-1,D)
    # p^i*(u+j*D)=D*(b+j*p^i)+1.
    b=(p**i*u-1)//D
    j=(-(b+h*u)*pow(p**i+D*h,-1,p))%p
    y=u+j*D
    assert gcd(y,p)==1
    return y
def example(p,K,big=False):
    N=p*(p**(K-1)+1);D=N-1
    X=list(range(1,N-K*(p-1)))
    # replace some entries to block all simple 1/h shortcuts in one example
    if (p,K)==(3,2):X=[1,2,3,4,5,7,8]
    s=F(1,D)
    pos=list(shifts(s,p,K))
    Y=[pin(p,K,N,i,h) for i,h,t in pos[:-1]]
    if (p,K)==(3,2):
        # 110 is congruent to 11 mod 33
        Y[Y.index(11)]=110
    if big:Y=[y+(z+1)*p*D*10**120 for z,y in enumerate(Y)]
    V=tuple([p*x for x in X]+Y)
    assert len(set(V))==N-1
    for l,(i,h,t) in enumerate(pos):
        fail=[z for z,y in enumerate(Y) if N*dist(y*t)<1]
        assert fail==([l] if l<len(Y) else [])
    assert ladder(V,p,K,s)==pos[-1][2]
    return V,pos
if __name__=='__main__':
    for p,K in [(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(5,2),(7,2)]:
        V,pos=example(p,K)
        print('N,p,K,positions,final',len(V)+1,p,K,len(pos),pos[-1][2])
        if (p,K)==(3,2):
            print(V)
            print('early simple denominators not vetoed',[j for j in range(2,len(V)+2) if all(x%j for x in V)])
            for i,h,t in pos:print(i,h,t,'vetoes',[x for x in V if (len(V)+1)*dist(x*t)<1])
    print('big replacement final',example(3,2,True)[1][-1][2])
